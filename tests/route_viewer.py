"""Exercise the comparison using the four pairs produced by route_reports.py."""
import argparse
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

from replayability import GAME


def verify(folder):
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        requests, errors = [], []
        page.on('request', lambda r: requests.append(r.url))
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.route('http://localhost/', lambda r: r.fulfill(path=GAME.with_name('playtest.html')))
        page.goto('http://localhost/')
        page.set_default_timeout(4000)
        files = page.locator('input[type=file]')
        review = page.locator('#review')
        slider = page.locator('#cursor')
        # A marker at the extraction boundary is zero on the new clock.
        # A door stop a second later must stay exactly a second later.
        shifted = page.evaluate('''()=>returnPath({
          extracted:true,extractionStart:2.25,elapsed:4,version:95,
          route:{points:[[0,0,0],[2,100,50],[3,140,70],[4,160,80]],actions:[],
                 checks:[[1,20,10,.25]],returns:[[2.25,110,55,'map',61]]},
          blocks:[{start:3.25,x:145,y:73,reason:'shut'}]
        })''')
        assert shifted['points'] == [[0,110,55],[.75,140,70],[1.75,160,80]]
        assert [e['t'] for e in shifted['events']] == [0,1]
        assert '61 ms' in shifted['events'][0]['title'] and 'Ease shut' in shifted['events'][1]['title']
        align = page.get_by_label('Compare return paths')
        for op in range(4):
            first, second = [folder/f'{op}{name}.json' for name in ['direct', 'assignment']]
            files.set_input_files([first, second])
            review.wait_for()
            report = json.loads(second.read_text())
            row = page.locator('tr').filter(has_text='Timed crossing')
            assert row.count() == int(op == 1)
            if op == 1:
                assert 'A → B' in row.inner_text() and 's left' in row.inner_text()
                values = page.evaluate("""()=>[
                  [[3,0,0,'B'],[24,1,1,'+'],[70,1,1,'A']],
                  [[9,0,0,'B']],[],[[1,0,0,'B'],[2,1,1,'B']]
                ].map(actions=>crossing({operation:'SHORT FUSE',task:'timer',route:{actions}}))""")
                assert values == ['B → A · 67.00 s · 53.00 s left (+30 s)',
                                  'B safe · second unfinished', 'Neither safe', '—']
            assert float(slider.input_value()) == report['elapsed']
            assert 'END' in page.locator('.runTitle').first.inner_text()
            page.locator('.runTitle input').last.uncheck()
            page.locator('select').last.select_option(value=str(report['completed']))
            assert page.locator('.runTitle input').last.is_checked()
            assert float(slider.input_value()) == report['completed']
            assert report['room'] in page.locator('.runTitle').last.inner_text()
            slider.press('Home')
            assert float(slider.input_value()) == 0
            slider.press('End')
            assert float(slider.input_value()) == report['elapsed']
            if op == 3:
                assert not align.is_visible()
                continue
            direct = json.loads(first.read_text())
            end = max(round(r['elapsed']-r['extractionStart'], 2) for r in (direct, report))
            align.check()
            assert float(slider.input_value()) == end
            assert 'RETURN' in page.locator('#stamp').inner_text()
            assert 'Site completed' not in page.locator('select').last.inner_text()
            slider.press('Home')
            assert 'END' not in page.locator('.runGrid').inner_text()
            menu = page.locator('select').last
            exit_label = menu.locator('option').filter(has_text='Extracted').inner_text()
            menu.select_option(label=exit_label)
            assert float(slider.input_value()) == round(report['elapsed']-report['extractionStart'], 2)
            assert page.evaluate('trace.height<=1020')
            # Exercise shifted coordinates at the second operator's start.
            page.locator('#trace').scroll_into_view_if_needed()
            x, y, room = page.evaluate("""data=>{
              const paths=data.map(returnPath),{route}=data[0],box=trace.getBoundingClientRect();
              const {left,top,z}=returnBounds(paths,route.width,route.height);
              const [,x,y]=paths[1].points[0];
              const room=route.rooms.find(([l,t,r,b])=>l<=x&&x<r&&t<=y&&y<b);
              return [box.left+(x*z-left)*box.width/trace.width,
                      box.top+(y*z-top)*box.height/trace.height,room?.[4]||'YARD']
            }""", [direct, report])
            page.mouse.move(x, y)
            assert page.locator('#place').inner_text() == room, (op, x, y, room)
            align.uncheck()
            assert page.evaluate('trace.height===1020')
            assert float(slider.input_value()) == report['elapsed']
        for w in [375, 768, 1440]:
            page.set_viewport_size({'width': w, 'height': 900})
            assert page.evaluate('document.body.scrollWidth<=innerWidth'), w
            page.locator('#trace').hover()
            assert page.locator('#place').is_visible()

        def load(variant):
            files.set_input_files([dict(name='run.json', mimeType='application/json', buffer=first.read_bytes()),
                                   dict(name='test.json', mimeType='application/json',
                                              buffer=json.dumps(variant).encode())])

        route = dict(report['route'], checks=[[1, 480, 1700, .4]], opens=1)
        load(dict(report, route=route, blocks=[dict(start=3, seconds=.3, x=480, y=1700, room='SECURITY')]))
        review.wait_for()
        menu = page.locator('select').last
        assert 'Door stop' in menu.inner_text() and 'Map · 0.4 s' in menu.inner_text()
        for t in ['1', '3']:
            menu.select_option(value=t)
            assert slider.input_value() == t
        for bad in [dict(points=[]), dict(points=[[0, -10, 38]]), dict(rooms=[]),
                    dict(actions=[[1, 3, 1, 'other']]), dict(checks=[[1, 2, 3, -1]])]:
            load(dict(report, route=dict(route, **bad)))
            page.get_by_text('Choose two valid Night Shift playtest reports.').wait_for()
            assert not review.is_visible()
        # A legacy path can be paired with a current report. Only the new
        # file has a source and location for the first frame back.
        old = json.loads(first.read_text())
        old['version'] = 90
        old['route'].pop('returns', None)
        new = dict(report, version=95, route=dict(route, returns=[[4, 480, 1700, 'CCTV', 87]]))
        files.set_input_files([dict(name='v90.json', mimeType='application/json', buffer=json.dumps(old).encode()),
                               dict(name='v95.json', mimeType='application/json', buffer=json.dumps(new).encode())])
        page.get_by_text('Back from CCTV · 87 ms', exact=False).wait_for(state='attached')
        menu.select_option(value='4')
        assert slider.input_value() == '4'
        for bad in [[4, 480, 1700, 'Other', 15], [4, 480, 1700, 'map', -1]]:
            load(dict(new, route=dict(route, returns=[bad])))
            page.get_by_text('Choose two valid Night Shift playtest reports.').wait_for()
        load(dict(report, version=89))
        page.locator('table').wait_for()
        assert not review.is_visible()
        assert requests == ['http://localhost/'] and not errors, (requests, errors)
        browser.close()
        print('Four route pairs, event jumps, compact layout, invalid input and legacy reports passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    verify(parser.parse_args().folder)
