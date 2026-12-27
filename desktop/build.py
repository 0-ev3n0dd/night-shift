"""Build offline desktop archives from the checked single-file game."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
import os
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TARGETS = {
    'Linux-x64': ('linux', 'amd64'),
    'Windows-x64': ('windows', 'amd64'),
    'macOS-Apple-Silicon': ('darwin', 'arm64'),
    'macOS-Intel': ('darwin', 'amd64'),
}


def archive(path, files):
    with ZipFile(path, 'w') as output:
        for name, data, mode in files:
            info = ZipInfo('Night-Shift/' + name)
            info.create_system = 3
            info.external_attr = (0o100000 | mode) << 16
            output.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=6)
    with ZipFile(path) as output:
        assert output.testzip() is None
        for name, data, _ in files:
            assert output.read('Night-Shift/' + name) == data


def build(dest, go, targets):
    subprocess.run(['node', 'dev.mjs', 'check', '--packed'], cwd=ROOT, check=True)
    game = ROOT / 'index.html'
    packed = game.read_bytes()
    digest = sha256(packed).hexdigest()
    dest.mkdir(exist_ok=True, parents=True)
    goroot = Path(subprocess.check_output([go, 'env', 'GOROOT'], text=True).strip())
    version = subprocess.check_output([go, 'version'], text=True).strip()
    common = [('START.txt', (HERE / 'START.txt').read_bytes(), 0o644),
              ('GO-LICENSE.txt', (goroot / 'LICENSE').read_bytes(), 0o644),
              ('BUILD.txt', f'{version}\nGame SHA-256  {digest}\n'.encode(), 0o644)]
    sums = []
    with TemporaryDirectory() as folder:
        tmp = Path(folder)
        (tmp / 'index.html').write_bytes(packed)
        copyfile(HERE / 'launcher.go', tmp / 'launcher.go')
        for target in targets:
            platform, arch = TARGETS[target]
            name = 'NightShift.exe' if platform == 'windows' else 'NightShift'
            env = dict(os.environ, GOOS=platform, GOARCH=arch, CGO_ENABLED='0',
                       GOTOOLCHAIN='local', GOPROXY='off', GOWORK='off')
            subprocess.run([go, 'build', '-trimpath', '-buildvcs=false', '-ldflags=-s -w',
                            '-o', name, 'launcher.go'], env=env, cwd=tmp, check=True)
            binary = (tmp / name).read_bytes()
            if packed not in binary:
                raise ValueError('Embedded game did not match the packed build')
            out = dest / f'Night-Shift-{target}.zip'
            archive(out, [*common, (name, binary, 0o755)])
            sums.append(sha256(out.read_bytes()).hexdigest() + '  ' + out.name)
            print(out, flush=True)
    html = dest / 'Night-Shift-Paper-Trail.html'
    html.write_bytes(packed)
    sums.append(digest + '  ' + html.name)
    (dest / 'Night-Shift-SHA256.txt').write_text('\n'.join(sums) + '\n')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--go', default='go', help='Go compiler name or absolute path')
    parser.add_argument('--target', choices=TARGETS, action='append')
    args = parser.parse_args()
    build(args.output.resolve(), args.go, args.target or TARGETS)
