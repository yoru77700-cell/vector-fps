# Validation plan

Run the dependency-light repository checks first:

```bash
python3 tools/check_game.py
```

For browser smoke coverage, start a local static server from the repository root:

```bash
python3 -m http.server 8765
```

The maintained desktop and mocked-controller smoke scripts used during development are `/home/ubuntu/test_regression.py` and `/home/ubuntu/test_pad.py` in the Manus validation environment. They exercise startup, keyboard/mouse input, weapon locker, mocked standard gamepad input, menu navigation, pause/resume, and page-error reporting.

Before a production push, also manually check the following matrix: all Easy/Normal/Hard selections; Endless, Boss Fight, and Nightfall; touch controls in landscape; fullscreen; device-optimization terms, acceptance, reload persistence, and reset; graphics settings; weapon save/load; and VR menu/API fallback. A browser test runner can be committed here later without forcing the standalone game into a module build.
