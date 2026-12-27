# Night Shift desktop playtest

The desktop launcher contains the original isometric game. It opens a local window or tab in an installed browser. Once extracted it needs no internet, separate game files or development tools.

1. Choose the archive for the system and extract the whole folder.
2. Run **NightShift.exe** on Windows or **NightShift** on Linux or macOS. Leave the launcher open while playing.
3. If a window doesn't open, visit [the local game](http://127.0.0.1:49637/) in the same browser each time. To choose a browser manually, start the launcher with `-serve`.
4. Close the game, then press Ctrl+C in the launcher to stop it.

The launcher only listens on IPv4 loopback and serves the embedded page at the root and `/index.html`. A second copy fails if the port is already busy. There is no server-side save folder or account. [Transfer an operator](../README.md#operator-backups) when changing between the web game, a standalone HTML file, a different browser and the desktop launcher.

The archives are unsigned test packages. If an operating system blocks one, use the single HTML file in a supported desktop browser. Keep normal security settings.

## Building

Use Node.js, Python 3 and the Go compiler. The build uses only standard libraries. It checks that the packed HTML matches the draft, copies it into a temporary build directory, compiles the launcher for each target, verifies the embedded game and reads back every ZIP member. Choose an output folder outside the repository.

```sh
node dev.mjs check --packed
python desktop/build.py ../playtest
python tests/desktop_package.py ../playtest/Night-Shift-Linux-x64.zip
```

The last command needs Linux x64, Chromium and Python Playwright. Use `--target Windows-x64`, `--target Linux-x64`, `--target macOS-Apple-Silicon` or `--target macOS-Intel` on the build command for a subset. Use `--go /path/to/go` if the compiler is outside PATH. Each run also writes the standalone HTML and a SHA-256 list for that set of targets. The script makes local files only.

## Mission branches browser kit

Run `python desktop/branch_playtest.py ../Night-Shift-Branches` from the project root to build the browser archive and interactive route comparison for [Steps 141–145](../docs/step145/README.md). Extract the archive before opening `index.html`. Open `Mission-Routes.html` to compare the eight selected reports.

## Phase 11 playtest

The current build writes `Night-Shift-Short-Fuse.html` and the requested archives. From **Mission Select**, choose **Short Fuse**. See the [acceptance notes](../docs/step140/README.md) for the tested build and outstanding platform checks.

## Step 125 verification

Built from the [Step 124 game](https://github.com/0-ev3n0dd/night-shift/commit/a094fda) with Go 1.27.5. The same toolchain produced identical checksums on two runs for all four archives and the HTML. The extracted Linux x64 launcher served byte-identical game data. Its integration test checked blocked paths and methods, second-launch handling, the hub, operator export, persistent selection and a playable field contract in Chromium.

The same test exported a staged Paper Trail win from a separate browser origin and imported the downloaded JSON into a different Linux career slot. After a reload the complete operator record matched, including the witness lead.

The final packed build passed 29 additional regression suites. They covered character poses, equipment, movement, doors, mission flow, operator progression, contracts, replay, navigation, HUD, integration and worker rendering. Each operator entered all four operations, a field contract, the hub and the range in a separate smoke check. These checks verify startup and behavior under scripted input.

Still open before general distribution are native Windows and macOS launch checks, operating system signing, physical GPU measurements, human difficulty and route checks, and review of release rights for all bundled assets. The Linux test used `-serve`, so automatic browser selection remains a manual check on every platform.
