# Asset workflow

`models/` contains the reviewable source artifacts for the first-person combat knife:

- `build_knife.py` — deterministic NumPy-based GLB generator.
- `vector-combat-knife.glb` — exported canonical asset.
- `vector-combat-knife-preview.png` — visual review image.

The deployed game is intentionally standalone: the GLB geometry is embedded in `index.html` rather than loaded from a runtime URL. If the model is changed, regenerate it with:

```bash
python3 models/build_knife.py models/vector-combat-knife.glb
```

Then update the embedded asset literal in `index.html`, run `python3 tools/check_game.py`, and complete the browser smoke checks before committing. NumPy is the only generator dependency; it is not required to play the hosted game.
