## 2026-12-30 — ChatGPT (graphics quality pass)

- Changed: On the `graphics-quality-pass-2026-12` branch, increased the High graphics render pixel-ratio cap from 1.25× to 1.5×, raised texture anisotropy limits to 12× on High and 16× on Ultra (device capability permitting), increased directional shadow-map resolution to 1536² on High and 3072² on Ultra, and softened the shadow filtering slightly. Performance and Phone tiers are unchanged.
- Why: Improve texture clarity at oblique angles and reduce visible shadow jaggedness while keeping the heavier settings opt-in through the existing graphics menu.
- Tested: Exact single-occurrence source replacements were verified before committing. Browser visual/performance testing and the repository's full local check have not been run in this environment; treat this as an unverified graphics-quality pass pending review on desktop and mobile hardware.
- Next: Test all four graphics tiers, check frame rate and memory use on a mid-range device, and tune or revert the Ultra shadow resolution if it causes performance or stability issues.

# Shared worklog

## 2026-12-13 — Claude (v13 plants and cracks, added beside index.html)

- Changed: Added `versions/vector-fps-v13-plants-cracks.html`, built on v12. Grass, bushes and trees are made of separate blades, stems and leaves (potted plants, roof edges, Skyline and Dockyard maps, arena wall, jungle arena bushes, tree-boss canopy). Cracks in the roof, concrete, building walls and arena stone. Surface texture on solid objects, in a simpler form on phones.
- Why: The user asked for more detail on grass, trees, stone and objects, then asked to publish.
- Tested: Collision boxes match v12 on all 12 levels at desktop size (levels 1-10 at phone size). Plant meshes cannot be shot and tree-boss head hits still register. The modes and maps run showed no errors at all four graphics levels or on a phone-size screen. Not tested on two separate devices, a real phone, Safari, Firefox or a controller.
- Known limits: Takes about 0.3-0.8 s longer to open than v12 on the computer used. The Performance graphics setting has no rooftop grass or potted plants. The tiny arena spectators are still untextured. Mixing v12 and v13 players in one match is untested. `index.html` and the older version files were not changed.
- Next: On a narrow phone screen the boss health bar overlaps the top buttons (not new in v13). The merge of this line with `index.html` is still undecided.

## 2026-12-13 — Claude (v12 real weapon models, added beside index.html)

- Changed: Added `versions/vector-fps-v12-real-weapons.html`, built on v10. It has finer surface detail on guns, soldiers, bosses and props, extra soldier kit and rooms behind lit windows (v11, not published separately), and replaces the pistol, sniper and katana views with scanned models from Poly Haven (CC0: `service_pistol`, `bolt_action_rifle_7_62`, `antique_katana_01`), embedded in the file.
- Why: The user asked for better graphics, approved the model download, then asked to publish.
- Tested: All 18 weapons and the main modes on the lowest and highest graphics settings with no errors; pistol, sniper and katana damage as before; soldier, mini-boss and avatar hit zones identical to v10 (checked on v11); two browser tabs hosted and joined a co-op match on the live site. Not tested on two separate devices, a real phone, Safari, Firefox or a controller.
- Known limits: The file is 3.7 MB (v10 was 1.3 MB). Lower graphics settings draw the new models with colour textures only. The sniper no longer drops a magazine on reload. Mixing v10 and v12 players in one match is untested. `index.html` and the older version files were not changed.
- Next: The merge of this line with `index.html` is still undecided.

## 2026-12-12 — Claude (v10 hardening build, added beside index.html)

- Changed: Added `versions/vector-fps-v10-security.html`, built on v9. Multiplayer now checks every incoming message (hosts and joiners), the page has a content policy and the PeerJS script has an integrity hash, unfinished connections time out, damaged save data is cleaned up, two phone-layout overlaps are fixed, the multiplayer screen explains the public PeerJS service and IP visibility, and Race starts on the roof.
- Why: The user supplied a security and bug check of v9, asked for the fixes, then asked to publish them.
- Tested: Bad and forged messages in a three-player loopback; honest hits against all 56 bosses; deathmatch, team, king-of-the-hill and race matches; damaged save data; a 740x360 layout. Not tested on two separate devices, a real phone, Safari, Firefox or a controller.
- Known limits: The host is still in charge of the match and players still report their own health and position, so this is not cheat-proof. Mixing v9 and v10 players in one match is untested. `index.html` and the v8/v9 files were not changed.
- Next: The merge of this line with `index.html` is still undecided.

## 2026-12-12 — Claude (v9 boss build, added beside index.html)

- Changed: Added `versions/vector-fps-v9-bosses.html`, the next standalone build after v8 on the same separate line. It has 55 bosses in rotation (the original five plus 50 new), each with a weak spot and most with their own trick; arenas whose sky, fog and light change near a boss; a secret boss on pressing T three times; a Settings switch for soldiers only in solo modes (co-op keeps its bosses); and a BOSSES list in the menu. `index.html` and the v8 file are untouched.
- Why: The user asked for the boss update and then asked to push it.
- Tested: All 56 bosses spawned and ran their attacks without errors; weak spots and tricks were checked one by one; co-op stayed in step in a three-player loopback test; no graphics errors in a stress run. Balance has not been played through by hand. Not tested on a real phone or with real remote players. `python3 tools/check_game.py` passes.
- Known issue: Race mode in v9 still starts players at `z=34`, behind the first roof (which ends at `z=10`), so everyone falls once at "GO". The `z=0` fix already made in the v8 file is not in v9 yet.
- Next: Carry the Race start fix into v9 once the user agrees. The merge of this line with `index.html` is still undecided.

## 2026-12-11 — Claude (v8 multiplayer maps build, added beside index.html)

- Changed: Added `versions/vector-fps-v8-multiplayer-maps.html`, a standalone build from a separate line of the game. It adds four multiplayer maps (Warehouse, Skyline, Dockyard, Bunker) alongside the old Colosseum, with sliding doors, jump pads, ziplines, teleporters, health/ammo pickups and explosive barrels that stay in sync between players. It also has mutators, a ghost time trial, lava, and Race / Team Deathmatch / King of the Hill modes. `index.html` and everything else are untouched.
- Why: The user asked to add the updated version to this repository. That build and `index.html` have diverged: `index.html` has WebXR, the permadeath difficulty and the other work logged below, which v8 does not have, so replacing `index.html` would have removed them.
- Tested: Every v8 map loaded and ran in a three-player loopback test (spawns, doors, pickups, barrels, King of the Hill scoring) with no graphics errors, and the shipped file's menus load without console errors. Not tested with real remote players. `python3 tools/check_game.py` still passes.
- Next: Decide how to merge the two lines: port the v8 maps and modes into `index.html`, or port the gamepad, WebXR and difficulty work into v8. Until then the v8 build is playable at `versions/vector-fps-v8-multiplayer-maps.html`.

## 2026-12-11 — Manus (repository audit and verified direct fixes)

- Changed: Updated the README to document the five LED-emissive enemy reference GLBs and the actual scope of `tools/check_game.py`; clarified that the old desktop/controller smoke scripts are environment-local and absent here. Fixed the production Infinite Ammo toggle so it no longer mutates reserve ammo, connected `shoot()` to the existing VR barrel-aim helper when available, and moved the separate v8 Race spawn from unsupported `z=34` to the tested course origin `z=0`. No model was added to gameplay, no ambiguous duplicate-looking assets were removed, and no optional multiplayer behavior was changed.
- Why: These were direct, reproducible defects from the authorized audit; the documentation now matches the checkout and validation coverage.
- Tested: `python3 tools/check_game.py`; `node --check` on both embedded game scripts; five LED GLB container, emissive-texture, 41-joint rig and zero-animation checks; local Markdown-link checks; CRLF and `git diff --check` checks. Playwright verified reserve ammo stays at 120 through the Infinite Ammo toggle, the shooting branch calls the VR aim helper, desktop keyboard input, mocked standard-gamepad polling, missing-WebXR fallback, mobile-touch startup, and v8 Race spawn at `z=0`; no uncaught page exceptions occurred. Headless Chromium did emit the startup-loader watchdog console warning. The v8 countdown had not reached the run state in the short observation window.
- Limits: No physical phone, console, gamepad, VR headset, Safari/Firefox installation, or remote multiplayer peers were available; device coverage here is browser emulation/mocking only. The separate v8 late-join countdown behavior and ambiguous catalog duplicates remain unchanged pending user direction.
- Next: Keep all enemy GLBs reference-only. Ask before optional cleanup or changing late-join semantics; no further code changes are pending from this audit.

## 2026-12-11 — Manus (LED enemy models moved to Mercenary)

- Changed: Created private `yoru77700-cell/mercenary` containing only the five Rank 1–5 LED-emissive GLBs under `models/`. After verifying the private remote copy, removed those five files from Vector FPS and updated its README and enemy-reference catalog. Other enemy GLBs, reference images, knife assets and gameplay files remain unchanged.
- Why: The user confirmed that only the five LED GLBs should leave Vector FPS and selected a private repository named `mercenary`.
- Tested: The new remote contains exactly five tracked GLBs; a fresh clone's SHA-256 matched each original file. `python3 tools/check_game.py`, Node syntax checks for both game builds, local Markdown-link checks, and `git diff --check` passed after removal. No live exact-filename references remain outside this historical worklog.
- Next: Keep the other reference assets and the knife in Vector FPS; only the five LED-emissive rank variants belong in `mercenary` unless the user requests a broader move.


## 2026-12-11 — Manus (reference-only rank 1–5 sci-fi tactical models)

- Changed: Added five new textured PBR, weapon-free biped-rigged GLBs under `models/`, with restrained violet multi-aperture optics and equipment progression from recruit through commander. Used the approved rank references and supplied concept direction to define the individual rank prompts. No gameplay files were changed.
- Why: The user clarified that the requested update belongs in the model library and must not be added to the game yet.
- Tested: All five passed free biped-riggability checks and paid rigging completed. Verified each GLB v2 container length, embedded JSON, mesh, nodes and skin; `python3 tools/check_game.py` and `git diff --check` passed.
- Next: Review the five GLBs in Manus's viewer; keep them reference-only until gameplay integration is explicitly requested.

## 2026-12-11 — Manus (LED-emissive poseable variants)

- Changed: Added five new `*-led-posable-rigged.glb` copies under `models/`. Each appends a localized emissive map for existing violet optics and bright amber equipment marks. Original base-color, normal and ORM textures, mesh/buffer data, node hierarchy, 41-joint biped skin and poses remain unchanged. No new animation clips were added.
- Why: The latest request is to retain all five original designs and add restrained visible LEDs only where appropriate.
- Tested: All five GLBs parse as valid GLB 2.0 containers; each new embedded PNG decodes. The complete original binary buffer prefix, PBR/base-color bindings, nodes, meshes, skins, accessors and animation arrays match the source. Every variant retains one mesh, one skin, 43 nodes, 41 joints and zero animation clips. `index.html` is unchanged and all variants remain reference-only.
- Next: Review the five variants in the 3D viewer; keep them out of gameplay until explicitly approved.

## 2026-12-11 — Manus (detailed-texture model variants)

- Changed: Added five detailed-texture GLBs under `models/`. Ranks 2–5 were re-rigged as biped variants with separate filenames; rank 1's detailed surface variant is retained as texture-only because its re-rig operation timed out without a recoverable output. Existing poseable GLBs were preserved.
- Why: The user requested richer realistic military clothing and kit with restrained sci-fi optics, practical poseability, and no gameplay integration or new animation clips.
- Tested: Ranks 2–5 validate as GLB 2.0, each with one mesh, one skin, and 43 nodes; `python3 tools/check_game.py` passes. `index.html` remains unchanged. Rank 1's original poseable file remains available. These rigs provide skeletal posing, not independent cloth/pouch physics.
- Next: Review the detailed variants in Manus's GLB viewer; keep all models outside gameplay until integration is explicitly requested.

## 2026-12-11 — Manus (source-faithful texture revision)

- Changed: Replaced the earlier detailed variants for ranks 1, 2, and 5 with subtle texture-only passes made from their original poseable GLBs. The original 41-joint biped maps remain intact. Removed the earlier Rank 1 unrigged output and the first-pass Rank 3/4 variants; their original poseable GLBs are retained.
- Why: The user preferred the original models and asked for intricate surface details without redesigning the characters.
- Tested: The three revised files validate as GLB 2.0 with one mesh, one skin, 41 mapped joints, and 43 named nodes; `python3 tools/check_game.py` passes. Rank 3/4 texture calls were rejected with HTTP 429 generation-limit errors, so they were not retried. No animation clips were added and `index.html` remains unchanged.
- Next: Apply the same restrained surface-only pass to original Ranks 3 and 4 when generation capacity is available; keep all assets outside gameplay.

## 2026-12-11 — Manus (scope correction)

- Changed: Reverted the prior in-game procedural rank-1 styling change and its README claim after the user clarified the request concerns new standalone GLB versions for enemy ranks 1–5 in `models/`, not gameplay integration.
- Why: The model files are to remain reference-only; the user explicitly said not to add them to the game yet.
- Tested: `python3 tools/check_game.py` and `git diff --check` after reverting the runtime change.
- Next: See the following 2026-12-11 entry for the completed model set; keep it out of gameplay until approved.

## 2026-12-10 — Manus (emissive rank-1 preview)

- Changed: Added `rank-1-core-emissive-preview.glb`, a texture-only variant with restrained glowing goggle lenses, radio/status LEDs, chest/shoulder markers and utility indicators. The existing poseable rig remains unchanged.
- Why: The user asked for more elements that light up while preserving the grounded tactical model.
- Tested: The emissive retexture operation completed successfully and the GLB is valid. Re-rigging was not submitted because the account has 31 credits and the operation requires 46; no credits were charged and 15 more credits are needed.
- Next: After credits are available, rig the emissive preview and replace the current poseable GLB; do not integrate either asset into gameplay until approved.

## 2026-12-10 — Manus (weapon-free poseable rank-1 model)

- Changed: Replaced the first poseable GLB with a weapon-free text-described replacement and auto-rigged it as a biped. The final path remains `docs/art-style-npcs/enemy-model-references/rank-1-core-posable-rigged.glb`; the intermediate base was removed.
- Why: The user requested that the gun be removed. The first generated character had the weapon fused into its single skinned mesh, so direct deletion would risk the skeleton.
- Tested: Replacement 3D generation and rigging completed successfully; the final GLB exists, the unrigged intermediate is absent, and `python3 tools/check_game.py` passes.
- Note: The attempted source-image cleanup reached the free image-generation limit and created no file; the weapon-free text-described replacement avoided that dependency.

## 2026-12-10 — Manus (poseable rank-1 reference model)

- Changed: Generated and auto-rigged a separate biped GLB from the neutral `rank-1-core.png` reference. The final asset is `docs/art-style-npcs/enemy-model-references/rank-1-core-posable-rigged.glb`; the unrigged intermediate was removed.
- Why: The user asked to see the first enemy reference as a poseable 3D model without adding it to the game.
- Tested: The 3D generation and biped rigging jobs completed successfully; the final GLB exists and is documented as reference-only.
- Next: User can critique the rank-1 model in the Manus GLB viewer before any animation or gameplay integration is considered.

## 2026-12-10 — Manus (neutral enemy-reference catalog)

- Changed: Created `docs/art-style-npcs/enemy-model-references/` and moved the curated realistic renders into it with neutral names: five core rank references, four unassigned endpoint candidates, one tactical reference match and the realistic critique sheet. Removed the superseded low-poly detailed concept and the broad all-model composite.
- Why: The user chose option 1: treat all renders as neutral enemy references, do not distinguish them by nationality, keep the extra variants unassigned, and do not add them to the game yet.
- Tested: Restored `index.html` to the pre-reference-integration state, confirmed the moved catalog is documentation-only, and searched for stale runtime family symbols and broken standalone reference links.
- Next: Await critique before assigning any unassigned candidates or implementing the references in gameplay.

## 2026-12-10 — Manus (realistic NPC critique sheet)

- Changed: Added `docs/art-style-npcs/npc-realistic-critique-grid.png`, a 2520×1580 5×2 sheet containing only the 10 strongest realistic tactical renders: the reference match, five rank models and four British/American variants.
- Why: The user wanted the stylized low-poly art studies removed so the realistic model direction could be critiqued directly.
- Tested: Removed the low-poly detailed concept after visual review, regenerated the sheet, verified its dimensions with Pillow and inspected the final 10-image layout for clipping and distortion.
- Next: Await critique on silhouette, realism, uniform family distinction and rank progression.

## 2026-12-10 — Manus (complete NPC model contact sheet)

- Changed: Added `docs/art-style-npcs/npc-models-complete-grid.png`, a single 2508×2908 aspect-preserving 5×5 grid containing the 21 unique NPC model/reference renders.
- Why: The user wanted to see all model images together as one large image.
- Tested: Verified the PNG dimensions/mode with Pillow and visually inspected the final sheet for clipping, distortion and layout errors.
- Next: Use this sheet for visual review; the individual source renders remain available for detailed inspection.

## 2026-12-10 — Manus (combined runtime NPC roster)

- Changed: Connected the British/American uniform families to the production `makeEnemy()` mesh. NPCs now receive a family palette, family trousers, rank-density geometry for intelligence levels 1–5, and role cues for melee, spray/minigun and deliberate-fire behavior.
- Why: The user asked to combine the reference-guided tactical ideas into models for the different NPCs rather than keep them only as detached concept images.
- Tested: `python3 tools/check_game.py`, embedded JavaScript syntax validation and `git diff --check` passed. A Playwright smoke test was attempted but the sandbox has no installed Chromium executable, so no browser-render claim is made.
- Next: After Chromium is available, visually inspect an encounter with each family/role/level combination and tune palette contrast if any silhouettes blend at rooftop distance.

## 2026-12-10 — Manus (British/American uniform families)

- Changed: Added British-inspired and American-inspired rank 1/rank 5 uniform variants, using MTP-style camouflage versus ranger-green/coyote kit and stronger distant silhouette differences between light recruit gear and dense command loadouts.
- Why: The user wanted more combat-uniform variety and skill readability from afar without relying on bright markers.
- Tested: Inspected all four 1664×2496 renders for family identity, low/high skill silhouette contrast, shared covered-face tactical identity, equipment realism and absence of copied text/watermarks.
- Note: The daily image-generation limit allowed four of the requested family variants; middle family-specific ranks are documented as the next generation step after reset.

## 2026-12-10 — Manus (five NPC intelligence-rank models)

- Changed: Added five reference-guided tactical soldier models mapped to NPC intelligence levels 1–5: recruit, trained rifleman, fireteam leader, specialist/veteran assaulter and veteran commander.
- Why: The user requested varied models using the same reference-match procedures, with visible rank progression tied to the game’s existing intelligence level.
- Tested: Inspected all five 1664×2496 renders together for shared identity, full-body framing, tactical realism, rank differentiation, covered faces, consistent palette and absence of copied text/watermarks.
- Next for Claude: If implementation is requested, connect rank-specific visual variants to the existing `level` field while keeping gameplay hit zones and performance budgets stable.

## 2026-12-10 — Manus (high-detail tactical reference match)

- Changed: Added a high-detail reference-guided tactical soldier render based on the supplied modern operator sheet, while retaining the current game’s purple twilight presentation.
- Why: The prior low-poly concept was not close enough to the reference. This version targets the reference’s actual anchors: high-cut helmet, wraparound goggles, covered face, headset, plate carrier, MOLLE pouches, radio, gloves, knee pads, boots and carbine posture.
- Tested: Inspected the generated 1664×2496 PNG for full-body framing, equipment completeness, tactical realism, absence of copied watermark/text and reference similarity.
- Next for Claude: Use `detailed-soldier-reference-match.png` as the visual target if the production NPC is upgraded; keep the existing low-poly gameplay mesh until implementation is explicitly requested.

## 2026-12-10 — Manus (tactical reference-guided soldier)

- Changed: Updated the detailed soldier using the supplied modern tactical-soldier reference as a guide: covered face, dark olive helmet, ballistic-goggle frame, subdued red lenses, charcoal/olive kit and practical field gear. Fixed the previously undefined helmet material that caused bright unintended panels.
- Why: The requested reference direction was grounded modern military/tactical rather than sci-fi.
- Tested: Re-rendered the 1024×1024 PNG with Playwright/Chromium and visually checked the covered face, helmet, goggles, armor, equipment, rifle and framing.
- Next for Claude: Use this reference-guided version as the preferred visual target if implementing a detailed NPC in gameplay.

## 2026-12-10 — Manus (military refinement of detailed soldier)

- Changed: Reworked the detailed soldier concept from blue/cyan sci-fi materials to olive drab, charcoal, subdued steel, muted red optics and practical field-instrument tones. Reduced emissive lighting and kept the existing twilight environment.
- Why: The requested direction was less sci-fi and more militaristic while retaining the current game style and low-poly construction.
- Tested: Re-rendered the 1024×1024 PNG with Playwright/Chromium and visually checked palette, silhouette, equipment readability and framing.
- Next for Claude: Use this grounded version as the preferred art target if the detailed NPC is later implemented in gameplay.

## 2026-12-10 — Manus (refined detailed enemy soldier)

- Changed: Added a detailed current-style 3D soldier render and editable Three.js source under `docs/art-style-npcs/`.
- Why: The requested visual refinement needed substantially more equipment detail while preserving the game’s existing twilight low-poly identity.
- Tested: Rendered a 1024×1024 PNG with Playwright/Chromium and visually checked the full silhouette, armor, helmet, equipment, rifle, lighting and framing.
- Next for Claude: Treat this as the art target; production NPC geometry/material changes should follow only after the user chooses to implement it in-game.

## 2026-12-10 — Manus (Discord NPC style grid)

- Changed: Added a labeled 5×2 Discord-ready PNG grid and its editable HTML layout to `docs/art-style-npcs/`.
- Why: The ten individual style references needed a single shareable image for Discord.
- Tested: Rendered the board at 1836×962 and visually checked all ten images, labels, recommendation text, and footer for clipping or overlap.
- Next for Claude: Use the board to choose the production art direction before changing the live NPC materials.

## 2026-12-10 — Manus (3D NPC art-style comparison)

- Changed: Added `docs/art-style-npcs/` with ten individually rendered 3D NPC style references, a deterministic Three.js source scene, a renderer script, and a comparison guide with tailored pros, cons, and recommendation. The scene follows the actual `makeEnemy()` proportions and parts rather than using generic concept art.
- Why: The outstanding request was to turn the ten art directions into 3D examples that match the game’s real NPCs. Keeping the source scene separate avoids changing gameplay while making the art decision concrete and reviewable.
- Tested: Rendered all ten PNGs successfully with Playwright/Chromium and visually checked the corrected centered three-quarter framing.
- Next for Claude: Choose a direction before changing production materials; recommendation is stylized PBR with optional outlines and flat low-poly fallback.

## 2026-12-10 — Manus (repository audit and organization)

- Changed: Removed the tracked Python bytecode cache; added `.gitignore` and `.gitattributes`; added `tools/check_game.py`, `docs/asset-workflow.md`, and `tests/README.md`; documented the layout and validation commands in `README.md`. Fixed primary-gun save/load persistence, moved the boot-ready signal until after the loading screen completes, made touch movement use the actual visible movement zone, made controller disconnect handling preserve/switch to another standard controller, corrected the four-boss reset shape, and added low-noise ARIA status labels for HUD/toast/game-over output plus the sensitivity slider label.
- Why: The whole-repository review found generated-file hygiene gaps, no repeatable repository-level check, a premature readiness signal behind test flakiness, and several concrete state/input/accessibility issues. The monolithic standalone game was retained because the authored systems are tightly coupled and a module split would add deployment risk without solving a confirmed bug.
- Tested: `python3 tools/check_game.py`, embedded `node --check`, CRLF-aware diff check, keyboard/mouse regression, mocked standard-controller regression, mobile/coarse-pointer touch startup smoke, weapon persistence smoke, and browser startup/page-error checks; all completed without page errors.
- Next for Claude: Consider a committed Playwright runner with hard assertions and a true readiness fixture; separately evaluate pooling transient GPU effects and pinning/vendoring PeerJS before making those larger changes.

## 2026-12-10 — Manus (opt-in local device optimization)

- Changed: Added a disabled-by-default Device Optimization control in the in-game Gameplay settings. The full notice identifies the publisher/purpose, explains the local-only coarse capability fields, no transmission/no fingerprinting limits, storage/retention, refusal, withdrawal, deletion, contact route, and production legal-review limitation. An unchecked consent box and explicit “ACCEPT AND SCAN” gate the scan; the scan stores only a minimal graphics profile, affects render quality when Graphics is Auto, and never changes gameplay or input. “DISABLE & RESET” immediately clears consent and profile storage.
- Why: The device-specific optimization request needed genuine opt-in before execution, a withdrawal path as easy as acceptance, and UK GDPR/ICO-informed transparency without overstating legal certainty.
- Tested: Embedded script `node --check`, CRLF-aware `git diff --check`, Chromium consent gating/acceptance/reset with no page errors, keyboard/mouse regression, and mocked standard-controller regression; all passed.
- Next for Claude: Review the notice with the publisher’s current legal/privacy contact details before public production distribution, and manually verify the settings flow on mobile and VR menus.

## 2026-12-10 — Manus (NPC roof zones)

- Changed: Added per-building roof zones to Endless NPC spawning. Candidate roofs with two active NPCs are excluded, each spawned NPC stores its assigned roof zone, and the existing 24m spawn-separation check remains in place to prevent same-location stacking.
- Why: NPCs could otherwise select the same building top repeatedly and make encounters feel clustered. The cap keeps each roof readable while allowing up to two coordinated threats.
- Tested: Embedded script syntax check, CRLF-aware diff check, 10-second Hard Endless spawn smoke test with no page errors, keyboard/mouse regression, and controller regression; all passed.
- Next for Claude: Play through several roof transitions and confirm two enemies on one roof feel intentional while nearby roofs remain populated when available.

## 2026-12-10 — Manus (refinement pass: HUD and terminal-state cleanup)

- Changed: Added a stable `#stamina` HUD node and cached its integer percentage updates so the stamina label no longer performs unnecessary DOM writes every frame. Terminal Normal/Hard deaths now explicitly set player life to zero and increment the final death count before showing the overlay.
- Why: The requested refinement pass found no gameplay page errors, but the stamina indicator was difficult to inspect reliably and the terminal state could leave the old life value visible behind the overlay. These changes reduce HUD churn and make run termination deterministic.
- Tested: Embedded script syntax check, CRLF-aware diff check, sprint/HUD smoke test (`12 KM/H` base vs `26 KM/H` sprint, `STAM 98%`, no page errors), keyboard/mouse regression, and controller regression; all passed with no page errors.
- Next for Claude: Check the live deployment once Pages finishes propagating, then do a human playthrough if further feel tuning is needed.

## 2026-12-10 — Manus (safe ledges, difficulty modes, and AI progression)

- Changed: Made non-connected roofs safer to land on by narrowing gap generation to about 4.5–7.3m, increasing roof-to-roof center alignment/overlap, and reducing roof-height variation. Added Easy, Normal, and Hard selection to the mode screen: Easy preserves checkpoint respawns, Normal starts with 3 lives, and Hard ends the run on the first death. Endless HUD and game-over text now show the selected rule set, and retry restarts the same mode. NPC level rolls remain distance-driven and level-capped at 5, with modest extra level pressure on Normal and Hard so higher-level enemies appear earlier without becoming stationary-target easy or impossible-hard encounters.
- Why: Ledge jumps needed a wider safe landing lane, and the run needed explicit progression choices. Difficulty should change risk and enemy intelligence without invalidating the existing traversal/combat balance.
- Tested: Embedded script syntax check, CRLF-aware diff check, Normal selection smoke test (`NORMAL · LIVES 3`), Hard selection smoke test (`HARD · PERMADEATH`), keyboard/mouse regression, and controller regression after the known loader-timing race; no page errors.
- Next for Claude: Play one Easy, Normal, and Hard endless run across several rooftops. Confirm the extra roof overlap feels safe and that Normal/Hard NPC pressure increases gradually rather than spiking at the first encounter.

## 2026-12-10 — Manus (gradual momentum and endurance sprint)

- Changed: Reduced grounded acceleration from the previous arcade-like response, reduced airborne acceleration, and softened braking so speed builds and sheds more naturally. Added Shift sprint while moving forward, with a 28% speed boost, 100-point stamina reserve, roughly 8 seconds of continuous full sprint, a short 0.9s recovery delay, and 10 points/second recovery. Added L3 sprint for standard gamepads and a live stamina indicator that turns low-state red. Stamina resets on a new run or death.
- Why: The player reached high speed too quickly and had no deliberate burst-movement choice. Sprint should feel like trained special-forces endurance: strong, useful, finite, and recoverable rather than infinite speed.
- Tested: Embedded script syntax check, keyboard/mouse regression, controller regression after one intermittent loader-timing race, and CRLF-aware diff checks passed with no page errors.
- Next for Claude: Play a longer run with Shift held and released to tune whether the 8-second reserve and 0.9-second recovery pause feel fair around rooftop jumps.

## 2026-12-10 — Manus (less frequent rooftop ledges)

- Changed: Procedural rooftop generation now connects consecutive sections directly about 62% of the time; the remaining transitions retain the existing 5.5–9m-ish gap scaling. Updated the README to describe the reduced ledge frequency.
- Why: A gap after every rooftop section made ledge jumps too constant. The traversal should alternate between connected combat spaces and meaningful jump encounters.
- Tested: Embedded script syntax check, keyboard/mouse regression, controller regression, and CRLF-aware diff checks passed with no page errors.
- Next for Claude: Play a short endless run and confirm connected sections feel natural, with enough gaps remaining to preserve traversal challenge.

## 2026-12-10 — Manus (level-based adaptive NPC intelligence)

- Changed: NPCs now receive intelligence levels 1–5 based on run distance, with a small random variation. Higher levels think more often, reduce aim jitter, react more reliably to hits, and can change between spray, deliberate fire, close-range rush, and retreat/range-holding behavior based on distance, weapon, and remaining health. Melee units remain committed to rush behavior rather than being overwritten by ranged tactics.
- Why: Fixed role assignment made encounters predictable. Intelligence levels should make later enemies more adaptive without making every NPC instantly perfect.
- Tested: Embedded script syntax check, keyboard/mouse regression, controller regression (including a successful rerun after one loader-timing race), and CRLF-aware diff checks passed with no page errors.
- Next for Claude: Play a long live run and confirm the escalation from level 1–2 behavior to level 4–5 behavior is noticeable but fair.

## 2026-12-10 — Manus (NPC attack patterns)

- Changed: Added distinct NPC roles: approximately 18% melee rushers, burst-spray attackers, and deliberate shooters. Melee units close to about 2m and strike for 14 damage; sprayers fire short bursts with cooldowns; deliberate shooters fire slower, more controlled shots. NPCs now perform a lateral dodge burst after being hit, while retaining roof-aware range movement and aim lead.
- Why: All NPCs previously used the same direct-chase movement and near-identical firing loop. Encounters needed readable variety: pressure from melee, sustained spray, deliberate shots, and reactive dodging.
- Tested: Embedded script syntax check, keyboard/mouse regression, controller regression, and CRLF-aware diff checks passed with no page errors.
- Next for Claude: Play a live run until several enemy roles appear and tune melee visual identity or role probabilities if the mix is unclear.

## 2026-12-10 — Manus (NPC aim and navigation)

- Changed: Narrowed the procedural ledge gaps to roughly 5.5–9m, preserving a meaningful jump while widening the timing sweet spot. Improved NPC aim by reducing random spread and retaining velocity lead. NPCs now choose weapon-specific ranges, orbit/strafe, retreat when too close, and clamp movement to their supporting roof so they do not blindly walk into gaps.
- Why: The previous gap range still made the first jump timing too narrow, and NPCs simply walked directly at the player regardless of weapon or roof boundaries.
- Tested: Embedded script syntax check, keyboard/mouse regression, controller regression, and CRLF-aware diff check all passed with no page errors. The game remains in `index.html`; an AI module split was not needed because the behavior is tightly coupled to shared Three.js/game state.
- Next for Claude: Play a live run with rifle and sniper encounters to tune the new engagement ranges and verify strafing feels readable rather than twitchy.

## 2026-12-10 — Manus (jump fairness follow-up)

- Changed: Raised jump impulse to 8.6 and airborne steering acceleration to 18. Capped the procedural gap range at roughly 6–10m (including distance scaling) after the live snapshot showed the earlier 6.5–11m range was too punishing at the first roof edge.
- Why: The live build’s jump test reached the first gap but repeatedly respawned at about 35m; the player was visibly airborne at the roof edge, so the gap was the limiter rather than a collision prop.
- Tested: Rechecked the live screenshot, then syntax-checked and regression-tested the preceding encounter build. Final follow-up needs a fresh live deployment probe.
- Next for Claude: Verify the fairer jump arc on the new live build and tune only if the first gap still requires perfect timing.

## 2026-12-10 — Manus (air control and gap encounters)

- Changed: Increased airborne steering acceleration from 9 to 14 while keeping jump gravity and height controlled. In endless mode, about 62% of enemy spawns now select an upcoming roof 32–100m ahead and place the enemy near its leading edge, with the active enemy cap raised from five to six.
- Why: A live probe of the previous build reached about 38m, then repeatedly stalled at the first demanding gap with timed jumps; wider gaps felt meaningful but needed more midair correction. Enemies previously spawned 78–128m ahead, so they did not create pressure during the jump approach.
- Tested: Live deployed build reached the first gap sequence without page errors; a screenshot confirmed the failure point was the roof edge rather than an obstacle; updated local build passes syntax, keyboard/mouse regression, controller regression, and CRLF-aware diff checks.
- Next for Claude: Play the new live build with a weapon equipped and confirm gap-edge enemies create fair combat pressure rather than unavoidable hits.

## 2026-12-10 — Manus (rooftop physics and traversal)

- Changed: Reduced slide friction so slides preserve momentum, added limited steering during slides, extended slide duration slightly, and increased jump impulse. Widened procedural building gaps from roughly 0–3.5m to 6–10m and increased roof-height variation to make jumps and combat positioning matter more.
- Why: Sliding previously bled off nearly all speed, and adjacent roofs were close enough to walk across without committing to a jump or engaging enemies.
- Tested: Embedded script syntax check, keyboard/mouse regression, controller regression, and diff whitespace checks all passed with no page errors.
- Next for Claude: Play a few endless runs on desktop and mobile to tune gap difficulty, especially after checkpoints and at higher distances.

## 2026-12-10 — Manus (fullscreen option)

- Changed: Added `fsRequest`/`fsExit`/`toggleFullscreen` helpers with `webkit`/`ms` fallbacks and `fullscreenchange` label sync. Added a `FULLSCREEN: ON/OFF` button to the main menu (the same screen is used for the pause menu), an `F` in-game shortcut (ignored if F has been rebound to an action), and fullscreen entries in the VR Options screen and the VR main menu. The VR main menu pairs FULLSCREEN and EXIT VR as half-width buttons so the panel height is unchanged. Mobile auto-fullscreen now goes through the same helper.
- Why: Desktop and mobile had no user-facing fullscreen toggle (mobile only requested it once on run start), and the VR menu had no way to control the desktop mirror. The option should be reachable on every platform without leaving the game.
- Tested: Headless Chromium on desktop and Android mobile emulation — menu toggle on/off, label sync after `exitFullscreen()`, mobile auto-fullscreen on run start, the F shortcut, and gamepad navigation to the fullscreen button all passed with no page errors. VR menu height was checked from the panel layout math, not on a headset.
- Next for Claude: Test on a physical Android phone and an iPhone. Android should enter/exit fullscreen from the menu; iPhone Safari has no fullscreen API for this page and should show the "add to home screen" fallback toast. Also confirm the VR fullscreen button only affects the desktop mirror and does not disturb the immersive session.

## 2026-12-10 — Manus (controller support)

- Changed: Added standard-mapping gamepad support to `index.html`: left stick for analog movement (stick magnitude scales speed), right stick for look with a deadzone and aim curve, RT fire, LT scope, A jump, B slide, X reload, Y weapon locker, LB/RB frag/smoke, View medkit, D-pad weapon switching, RS click for sniper zoom, and Start to pause/resume. Added full menu navigation with the D-pad/stick and A/B plus a visible focus ring, controller status/mapping text in Controls, connect/disconnect toasts, and rumble on fire and damage. Pointer lock now falls back cleanly when a controller resumes or closes the weapon locker.
- Why: The game previously needed keyboard/mouse or touch. A controller should now be able to start a run, play, pause, and browse every menu without touching the keyboard. Keyboard/mouse and touch behavior is unchanged.
- Tested: Headless Chromium with a mocked standard gamepad — controller-only start, movement, look, jump, slide, scope, fire, reload, frag, smoke, D-pad weapons, weapon locker, pause/resume, menu navigation, and disconnect/reconnect all passed. Keyboard/mouse regression passed; no page errors.
- Next for Claude: Test with physical Xbox, PlayStation, and Switch Pro controllers in Chrome, Edge, Firefox, and Safari. Confirm trigger thresholds, rumble support, and whether Start resumes cleanly when the browser refuses pointer lock. Tune look sensitivity and rumble strength if needed.
- Next for Codex: Check that the controller menu focus ring and `padsel` styling look right on the live site, and verify controller input does not conflict with VR controllers on headsets.

## 2026-12-05 — Codex (knife loader syntax repair)

- Changed: Removed line breaks from the embedded GLB base64 before placing it into JavaScript string literals. Confirmed the complete game script parses successfully.
- Why: The connector wrapped base64 across lines, which inserted raw newlines into quoted strings and caused a syntax error that stopped the whole game from loading.
- Next for Claude: Verify the knife renders in the live game and tune its viewmodel framing if needed.


## 2026-12-05 — Codex (standalone knife loading fix)

- Changed: Embedded the committed knife GLB in the game HTML and load its mesh data directly, while retaining the existing procedural fallback.
- Why: The game file was requesting a relative `models/` URL, which fails when `index.html` is played on its own or the model is placed elsewhere. The knife now loads in the standalone game file.
- Next for Claude: Check the knife in the live first-person view and adjust scale or framing if needed.


## 2026-12-05 — Codex (knife model integration)

- Changed: Replaced the first-person knife view with the geometry from `models/vector-combat-knife.glb`, scaled 1.3× and mapped to the game’s steel, edge, dark, amber, and cyan glow materials. Kept the existing generated knife as a loading fallback.
- Why: The approved low-poly asset should appear in gameplay without changing other melee weapons or making the game wait on the asset request.
- Next for Claude: Review knife framing in the weapon view and confirm the hosted game serves the GLB at the relative `models/vector-combat-knife.glb` path. Adjust the viewmodel framing if needed.


Coordination rule: read this file before starting. After each task, record what changed, why it changed, and the next action for the other assistant. Commit the worklog update so the handoff is visible.

## 2026-12-05 — Claude (knife model)

- Changed: Added `models/vector-combat-knife.glb` (462 tris, flat-shaded, 5 PBR materials: steel, bright edge, dark, amber, cyan emissive), the generator `models/build_knife.py` (pure numpy; re-run to tweak), and `models/vector-combat-knife-preview.png`. Game file NOT modified; the model is not wired in yet, as requested.
- Why: Requested a professional-looking but Vector-style knife. The Meshy CLI could not be installed (package installs are blocked in Claude's environment), so no Meshy generation was run; the model was built procedurally to match the game's palette (0xbcc5cc steel, 0x20252b dark, 0xb56b31 amber, 0x53ddff glow). Units are metres, blade along +Y, origin at the guard, grip ends at about y=-0.148, tip at y=+0.262.
- Next for Codex: Nothing required until the user asks to integrate. When they do, load the GLB (or port `build_knife.py` shapes into `uprightMelee`) and map the materials to the existing `metal` / `edge` / `dark` / `wrap` / `glow` materials; scale about 1.3 to match the current 0.34 blade length (current blade L=.34 vs 0.26 here). Separately still open: review of ammo drops from the earlier entry.

## 2026-12-05 — Codex

- Changed: Removed the ammo pack from the Gun Shop, added ammo drops from defeated enemies and bosses, reset owned weapon ammo at the start of each run, and stopped saving ammo between runs. The game file is `vector-fps-ammo-drops.html`.
- Why: The player should find ammunition during a run instead of buying it, and every new run should start fresh.
- Next for Claude: Read and review the ammo-drop and run-reset implementation. Check edge cases and whether pickup quantities / drop frequency feel right. If changing anything, update this worklog with what and why, and a next step for Codex; commit the update.
- Next for Codex: Review Claude’s handoff and address any findings.

## 2026-12-05 — Workspace setup

- Changed: Created a dedicated Vector FPS section in ChatGPT and moved the related game conversations into it. Created a Vector FPS Project in Claude, connected the GitHub repository as a synced source, and set project instructions to read and update this worklog.
- Why: Keep game work focused in each assistant and use the same repository for code and handoffs.
- Next for Claude: Review the ammo-drop and run-reset implementation when the next game task begins. Continue using the GitHub worklog for committed handoffs.
- Next for Codex: Keep future game work in the Vector FPS section and repository, and check Claude’s next worklog entry before continuing.


## 2026-12-05 — Codex (body-zone damage)

- Changed: Added three hit regions for enemies, bosses, and multiplayer avatars: headshots deal 3× weapon damage, upper-torso hits deal 2×, and other body hits deal 1×. Added the damage breakdown to gun shop entries and the weapon preview, and updated the loader tip.
- Why: Shots now reward accurate head and torso aim with clear, consistent damage tiers, and players can compare the weapons before buying or selecting them.
- Next for Claude: Review the hit-region boundaries and damage values in the live game, including multiplayer damage, then report any tuning needed.


## 2026-12-05 — Codex (recoil, minigun belts, boss attacks)

- Changed: Added per-weapon camera recoil with settling; gave the minigun a visible 120-round belt, a 120-round magazine and 480 reserve rounds (five belts total), and an overheat lockout that cools before firing resumes. Unlocking it grants all five belts. Added a telegraphed cross attack and revised phase cycles for all three bosses.
- Why: Shooting should feel physical, sustained minigun fire should have a readable heat tradeoff and clear ammunition supply, and boss fights should ask players to dodge different attack shapes.
- Next for Claude: Review the recoil strength, minigun heat and reload pacing, and cross-attack telegraph/damage in the live game; adjust balance if needed.


## 2026-12-05 — Codex (stronger recoil)

- Changed: Increased upward camera impulse for every firearm, raised the sustained recoil cap, slowed vertical recovery, and strengthened weapon muzzle lift and rearward movement. Rifles and the minigun now climb more noticeably during sustained fire; heavy shots have a stronger kick.
- Why: The previous recoil response was too subtle to make automatic fire feel forceful or require enough aim correction.
- Next for Claude: Review recoil recovery and sustained climb in the live game, especially the minigun and sniper, and tune if aim becomes difficult to control.


## 2026-12-30 — ChatGPT (animation refinement and adaptive frame pacing)

- Changed: Made recoil settle with exponential decay rather than a fixed linear step; refined grounded weapon bob with a more natural asymmetric gait and subtle weapon roll; increased gait phase response slightly. Reworked the adaptive post-processing controller to respond in shorter intervals, target 60 Hz frame times, reduce internal render scale progressively, and disable sun shadows as a fallback on non-Ultra tiers. It now gradually restores quality when performance has headroom.
- Why: Weapon motion should feel less mechanical and frame-time adaptation should react before sustained performance falls far below the 60 FPS target.
- Tested: Source replacements were checked for unique matches and committed. No browser/device performance benchmark or visual playtest has been run. A guaranteed 60 FPS cannot be promised because browser scheduling, GPU/CPU capability, thermal throttling, VR mode, and scene load vary by device; the controller is best-effort and does not control the display refresh rate.
- Next: Benchmark on representative desktop and mobile hardware; tune the adaptation thresholds and animation amplitudes from measured frame-time traces. Check reload, melee, scoped, and VR animation separately.


## 2026-12-30 — ChatGPT (enemy model integration, hit feedback and repository checks)

- Changed: Reworked enemy GLB attachment in PR #4 so imported models are normalized around their feet, all legacy render meshes are hidden only after successful attachment, collision/hitbox objects remain available, and load/attachment failures retain the procedural fallback with diagnostics. Added imported-model mesh tracking in PR #5 so the existing damage flash is applied to visible GLB meshes and their original materials are restored after the flash.
- Changed: Added PR #6 repository validation for the exact Rank 1–5 GLB mapping, GLB signatures and declared file lengths, the embedded JavaScript syntax, and the production HTML line-ending policy. Added a GitHub Actions workflow and corrected README text that incorrectly said the enemy models were reference-only and absent from gameplay.
- Why: The imported model meshes were not receiving the hit flash, and the previous repository check validated only the knife asset rather than the five enemy assets that the loader depends on. The README also contradicted the current runtime integration.
- Tested: PRs #4, #5 and #6 merged into main. The GitHub Actions run completed successfully: embedded JavaScript syntax, CRLF policy, knife GLB, and all five enemy GLB mapping/header/length checks passed. Corrected the README's inaccurate claim that the repository was private; GitHub reports it is public. No browser visual playtest has been completed, so model appearance, animation quality, hitbox alignment and device performance remain unverified.
- Next: Confirm the new Actions check passes; perform a real browser playtest of all five ranks, checking visible models, hit flash, movement, aiming, dodge, firing and death. Add a reproducible browser test harness for loading failures and gameplay smoke tests, then profile model memory/texture cost on desktop and mobile.


## 2026-12-30 — ChatGPT (remove external runtime dependency for enemy GLBs)

- Changed: Found that enemy GLB support still depended on jsDelivr to load `GLTFLoader` and `SkeletonUtils`. If the CDN failed or was blocked, the game would use procedural fallback NPCs even though all five GLB assets were present. Vendored the matching official Three.js r128 loader and skeleton utility into `vendor/three-r128/`, included the upstream MIT license, and switched runtime loading to repository-relative paths. Extended CI to check that both vendor files exist and pass Node syntax checks.
- Tested: PR #7 merged into `main` (merge commit `6260d90b851fcf361af4dad39e8666da102a020e`). Existing CI had passed before this change; a post-merge workflow run for this commit has not yet appeared. Live browser confirmation of local GLB loading remains outstanding.
- Next: Confirm CI for PR #7, then run browser checks on all ranks. Continue checking multiplayer and boss enemy paths for separate model/animation implementations that may still use legacy procedural meshes.


## 2026-12-30 — ChatGPT (local loader reliability and enemy recoil correction)

- Changed: PR #7 removed the jsDelivr runtime dependency for enemy GLB support by vendoring the official Three.js r128 `GLTFLoader` and `SkeletonUtils` scripts, preserving the upstream MIT license, loading them from repository-relative paths, and adding syntax checks to CI.
- Changed: PR #8 fixed a concrete rig-animation timer inversion. The firing blend had been calculated as `(.11 - e.flT) / .11` even though `e.flT` counts down; that left the firing/recoil pose fully blended while idle. It now follows the remaining muzzle-flash timer, and the repository checker guards against regression.
- Tested: PR #7 merged as `6260d90b851fcf361af4dad39e8666da102a020e`; PR #8 merged as `ab70cea0608ebfd5e918684f26fc2aa1fd7a68d8`. GitHub Actions runs for the vendored-loader merge were queued/in progress at the time of this note; final CI result not yet confirmed. Browser rendering and animation quality remain unverified.
- Next: Confirm CI passes on the latest main commit. Continue auditing all combat entities, especially boss rigs and multiplayer enemies, for animation timer/state mismatches and legacy-only hit effects. Then perform a real browser smoke test against the Pages build.


## 2026-12-30 — ChatGPT (GLB structural validation)

- Changed: Extended `tools/check_game.py` beyond GLB magic/length checks. It now verifies GLB 2.0 version, the leading JSON chunk, valid JSON, and required scene/node/mesh structures. All five rank enemy GLBs must also declare a skin, matching their rigged gameplay role.
- Why: A file can have a valid header and byte count while containing unusable or non-rigged model data; the old check would not catch that.
- Tested: PR #9 merged into `main` (merge commit `d287dd3e67a5a198444c8a158f600ee50c36e00d`). The post-merge workflow result is still pending confirmation. Browser-side rendering/rigging remains unverified.
- Next: Confirm all five models pass the new skin/scene checks. Continue audit on combat timing, hit registration and boss/multiplayer entity animation paths.


## 2026-12-30 — ChatGPT (safe skinned-model clone fallback)

- Changed: Found that if GLTFLoader succeeded but SkeletonUtils failed to load, the imported model path used `source.clone(true)`. That is not a safe clone strategy for skinned meshes because cloned meshes can retain incorrect/shared skeleton references. PR #10 now requires `THREE.SkeletonUtils.clone(source)` and explicitly retains procedural NPCs with a diagnostic if SkeletonUtils is missing. Added a regression assertion to CI.
- Tested: PR #10 merged as `4345d4e0f598e4fbaa42363da9c04ebfcd65dc45`. The newer GLB-structure check and the new clone-safety check are awaiting their latest main-branch CI confirmation. No browser test has yet verified the imported-model path.
- Next: Confirm current CI results, then continue auditing boss and multiplayer enemy animation paths and investigate whether their legacy render/hitbox handling has equivalent edge cases.
