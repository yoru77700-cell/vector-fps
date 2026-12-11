# Validation plan

Run the dependency-light repository checks first:

```bash
python3 tools/check_game.py
```

For browser smoke coverage, start a local static server from the repository root:

```bash
python3 -m http.server 8765
```

The desktop and mocked-controller smoke scripts previously used during development (`/home/ubuntu/test_regression.py` and `/home/ubuntu/test_pad.py`) were environment-local and are not included in this checkout; they were also unavailable in the current audit environment. Do not treat them as reproducible repository commands. The checked-in automated validation is `python3 tools/check_game.py`; the remaining coverage below is a manual matrix until a project-local browser test harness is added.

Before a production push, also manually check the following matrix: all Easy/Normal/Hard selections; Endless, Boss Fight, and Nightfall; touch controls in landscape; fullscreen; device-optimization terms, acceptance, reload persistence, and reset; graphics settings; weapon save/load; and VR menu/API fallback. A browser test runner can be committed here later without forcing the standalone game into a module build.
