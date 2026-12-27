"""Run the Step 85 desktop protocol from a clean output directory."""
import argparse
from pathlib import Path
from subprocess import CalledProcessError, run
import sys

from firefight import GAME


def validate(args):
    baseline = args.compare.resolve(strict=True)
    if baseline.samefile(GAME):
        raise ValueError('Choose a separate baseline HTML file')
    folder = args.output
    folder.mkdir(parents=True, exist_ok=False)

    def invoke(script, *params):
        run([sys.executable, Path(__file__).with_name(script), *params], check=True)

    gate = [] if args.allow_software else ['--require-hardware']
    browser = ['--browser', args.browser] if args.browser else []
    reports = []
    runs = [('forward', baseline, GAME, 1), ('reverse', GAME, baseline, 1)]
    if not args.fresh_only:
        runs.append(('repeat', baseline, GAME, 4))
    for name, before, after, cycles in runs:
        print('Starting', name, flush=True)
        path = folder / (name + '.json')
        invoke('transitions.py', '--compare', before, '--build', after, '--frames', '240',
               '--cycles', str(cycles), '--output', path, *browser, *gate)
        reports.append(path)
    live = folder / 'live.json'
    invoke('long_session.py', '--displays', '--output', live, *browser, *gate)
    invoke('combat_report.py', *reports, '--live', live, '--output', folder / 'paired.csv', *gate)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, required=True, help='Earlier packed index.html')
    parser.add_argument('--output', type=Path, required=True, help='New directory for raw reports and CSV')
    parser.add_argument('--browser', help='Path to desktop Chrome or Chromium')
    parser.add_argument('--allow-software', action='store_true', help='Allow software diagnostics')
    parser.add_argument('--fresh-only', action='store_true', help='Omit the four repeated cycles')
    try:
        validate(parser.parse_args())
    except CalledProcessError as error:
        raise SystemExit(error.returncode) from None
    except (FileExistsError, FileNotFoundError, ValueError) as error:
        parser.error(str(error))
