"""Play a fixed direct route and one assignment route on the other three operations."""
import csv
from hashlib import sha256
from pathlib import Path
from shutil import which
import sys

from playwright.sync_api import sync_playwright
from replayability import DRIVER, GAME
from rendering import open_build


def compare(destination, game):
    digest = sha256(game.read_bytes()).hexdigest()
    with sync_playwright() as runner, destination.open('w', newline='') as report:
        browser = runner.chromium.launch(executable_path=which('chromium'))
        writer = None
        for op in (1, 2, 3):
            fingerprint = None
            for plan in ('direct', 'assignment'):
                page = open_build(browser, game)
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                result = page.evaluate(DRIVER, dict(operation=op, plan=plan, hz=30, recover=True))
                assert not errors, errors
                assert not fingerprint or fingerprint == result['fingerprint']
                fingerprint = result['fingerprint']
                row = {key: result[key] for key in (
                    'scenario', 'operation', 'plan', 'entry', 'task', 'room', 'completed',
                    'outcome', 'leg', 'time', 'limit', 'hp', 'rank', 'shots', 'hits', 'guards',
                    'violations', 'contact', 'distance', 'waits', 'fingerprint')}
                row.update(page.evaluate('({base:contractFee(),reason:failure,cleared:enemies.filter(cleared).length})'))
                print(row, flush=True)
                if not writer:
                    writer = csv.DictWriter(report, fieldnames=row.keys(), lineterminator='\n')
                    writer.writeheader()
                writer.writerow(row)
                report.flush()
                page.close()
        browser.close()
    assert digest == sha256(game.read_bytes()).hexdigest()
    print(digest)


if __name__ == '__main__':
    compare(Path(sys.argv[1]), Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else GAME)
