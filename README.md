# Vector FPS

A single-file browser game. Open `index.html` in a modern browser to play.

Keyboard/mouse, touch, and standard-mapping gamepads (Xbox, PlayStation, Switch Pro) are supported. Controller: left stick move, right stick look, RT fire, LT scope, A jump, B slide, X reload, Y weapon locker, LB frag, RB smoke, View medkit, D-pad switch weapons, RS click sniper zoom, Start pause. Menus work with the D-pad/stick and A/B.
Movement now builds momentum more gradually and brakes more naturally. Hold Shift while moving forward to sprint; sprinting gives a 28% speed boost, drains a 100-point endurance reserve in about 8 seconds of continuous effort, then recovers after a short breath. L3 is sprint on controllers.
Endless difficulty options are Easy (the original checkpoint-respawn behavior), Normal (3 lives), and Hard (permadeath). NPC intelligence still rises with run distance and now gets a modest additional level-pressure bump on Normal and Hard, capped at level 5 so the encounters stay challenging without becoming impossible.

Fullscreen is available from the main/pause menu on desktop and mobile, with `F` as an in-game shortcut. On phones the game still enters fullscreen automatically when a run starts. The VR menu also has a fullscreen toggle for the desktop mirror; the headset view is always immersive.

Endless rooftop traversal now uses momentum-preserving slides with steering, stronger jumps, controlled gap widths, more varied roof heights, and stronger midair correction.
Rooftop sections sometimes connect directly, reducing how frequently ledge jumps appear. Remaining jumps use more roof overlap, smaller gap ranges, and gentler height changes to leave a safer landing clearance.

Endless encounters now place many enemies near the leading edge of upcoming roofs, so they can pressure jumps across the gaps instead of spawning far behind the player.
NPCs now lead moving targets with tighter aim, maintain weapon-specific engagement ranges, strafe, retreat when pressured, and stay within their roof boundaries instead of blindly chasing across gaps.
Endless roof zones now cap active NPC occupancy at two per building top, with spawn spacing still preventing them from stacking in the same location.
They now also use distinct roles: burst spraying, deliberate fire, melee rushes, and short dodge bursts after taking hits.
NPC intelligence increases with distance: higher-level NPCs think more frequently, tighten their aim, change tactics based on range and health, can rush at close range, and dodge more reliably after being hit rather than following a fixed role forever.

Device optimization is optional and disabled by default. From the in-game **GAMEPLAY** settings, **VIEW TERMS & ENABLE** opens the full notice before any scan can run. The scan requires an unchecked, affirmative acceptance and then reads only coarse local graphics capabilities (such as WebGL limits, pixel-ratio band, viewport band, coarse pointer/touch availability, and performance-API availability). It does not collect or transmit identifying device fingerprints, renderer strings, user-agent strings, IP addresses, or persistent identifiers. The resulting minimal graphics profile stays in local browser storage and affects render quality only. **DISABLE & RESET** withdraws consent and clears the profile; refusing has no effect on access to the game. The notice is UK GDPR/ICO-informed product wording, not legal advice or a guarantee of compliance; obtain a current privacy review before production distribution.

## Repository organization and validation

`index.html` remains the standalone production artifact because the game’s rendering, input, multiplayer, WebXR, and UI state are tightly coupled. `models/` contains the knife generator, exported GLB and preview, plus the five Rank 1–5 gameplay enemy GLBs referenced by the loader. The detailed-texture rank assets are used for Ranks 1, 2 and 5; the lighter sci-fi assets are used for Ranks 3 and 4. The older reference variants remain available for comparison. The game vendors the matching Three.js r128 `GLTFLoader` and `SkeletonUtils` scripts under `vendor/three-r128/` so enemy model loading does not depend on jsDelivr being reachable at runtime; these upstream files retain their Three.js MIT licensing headers. The embedded-asset workflow is documented in [`docs/asset-workflow.md`](docs/asset-workflow.md). `tools/check_game.py` checks embedded JavaScript syntax, production line endings, the rank-to-file mapping, GLB headers/lengths for the knife and all five enemy assets, and the vendored loader files. GitHub Actions runs these checks on pushes and pull requests. [`tests/README.md`](tests/README.md) documents the remaining browser smoke-test matrix.

`versions/` holds standalone builds from other lines of the game that are not yet merged into `index.html`, such as the v8 multiplayer-maps build and the v9 boss build.

Run the repository check from the project root with `python3 tools/check_game.py`. The deployed HTML intentionally uses CRLF line endings; `.gitattributes` records that policy, and `.gitignore` excludes generated Python caches and local tooling output.

## NPC art-style comparison

A repository-grounded 3D comparison of ten art directions is available in [`docs/art-style-npcs/`](docs/art-style-npcs/). The renders reuse the proportions and parts from the real `makeEnemy()` builder; the source scene and re-render command are documented there.
The neutral realistic enemy-model catalog is [`docs/art-style-npcs/enemy-model-references/`](docs/art-style-npcs/enemy-model-references/). These references are not connected to gameplay yet.

## Shared handoff

Read [`WORKLOG.md`](WORKLOG.md) before making changes. After each task, add a dated note describing what changed, why, and the next action for the other assistant. Commit the update so the other assistant can see it.

This repository is public. Do not commit API keys, credentials, private user data, or other secrets. If the repository is intended to become private, change its visibility in GitHub repository settings and verify that the GitHub Pages deployment and assistant integrations still have the required access.

## Visual references

The neutral realistic enemy-reference catalog is [`docs/art-style-npcs/enemy-model-references/`](docs/art-style-npcs/enemy-model-references/). These files are reference-only and are not added to gameplay.
