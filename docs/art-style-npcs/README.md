# 3D NPC art-style comparison

[Download the complete NPC model contact sheet](npc-models-complete-grid.png) — 21 unique model/reference renders in one 5×5 aspect-preserving grid.

[Download the realistic-only critique sheet](npc-realistic-critique-grid.png) — 10 tactical renders with the stylized low-poly studies removed.

[Download the Discord-ready 5×2 grid](npc-art-styles-grid.png) · [Open the editable grid layout](grid.html)

These references use a deterministic Three.js scene built from the same proportions and visual parts as `makeEnemy()` in [`index.html`](../../index.html): low-poly legs, armored torso, shoulder spheres, helmet, visor, chest plate, pouches, boots, and the standard rifle silhouette. They are style studies, not a gameplay code change.

## Refined detailed soldier

[Open the high-detail tactical reference match](detailed-soldier-reference-match.png)

The reference-match version is the preferred tactical target: it uses the supplied guide for the helmet, wraparound goggles, covered face, plate carrier, MOLLE pouches, radio/headset, gloves, knee pads, boots and carbine posture. It is intentionally delivered as a high-detail visual target; the live game still uses its existing low-poly NPC mesh.

[Open the detailed current-style enemy soldier render](detailed-soldier.png) · [Open the editable Three.js source](detailed-soldier.html)

This is a more developed hero treatment of the current style, revised using the supplied modern tactical-soldier reference as a guide. It keeps the game’s low-poly silhouette language while adding a covered face, dark helmet, ballistic-goggle frame, segmented armor, chest fasteners, tactical pouches, harness straps, gloves, knee and elbow protection, comms, radio antenna, backpack, utility canisters, decals, and a detailed rifle. It is a visual concept asset and does not replace the production NPC yet.

## The ten options

## NPC intelligence rank set

## Combined production NPC roster

The production NPC mesh now combines the rank, family and combat-role ideas into one lightweight runtime model. Every spawn keeps the existing collision and AI fields, while `makeEnemy()` selects the following visual treatment:

| Runtime dimension | Combined model treatment | Readable cue |
|---|---|---|
| Family | British-inspired MTP olive/tan palette or American-inspired ranger-green/coyote palette | Uniform and trouser color block |
| Level 1–2 | Base helmet, vest and light pouches | Clean, low-density recruit/trained silhouette |
| Level 3 | Added center chest rank plate | Team-leader silhouette |
| Level 4 | Additional shoulder/armor blocks | Specialist/veteran bulk |
| Level 5 | Tall rear command/antenna silhouette | Commander/elite profile |
| Melee | Close-combat chest/waist accent | Rush threat reads differently from firearms |
| Spray / minigun | Extra weapon-facing mass and existing heavy weapon geometry | Aggressive sustained-fire profile |
| Deliberate fire | Compact optic-like chest/weapon accent | Precision threat profile |

The family choice is cosmetic and randomized per spawn; intelligence level remains driven by the existing distance and difficulty logic. The new decorations are presentation-only and do not replace the established hitboxes, controller paths, or AI behavior.

## British and American uniform families

The first and fifth ranks now have distinct uniform families so nationality-inspired silhouettes and skill level can be read at distance without bright arcade markers:

| Family | Low-skill silhouette | High-skill silhouette | Visual language |
|---|---|---|---|
| British-inspired | [Rank 1](british-rank-1.png) | [Rank 5](british-rank-5.png) | MTP-style camouflage, tan/olive helmet cover, lighter recruit kit versus scrim-covered helmet, long radio antenna and dense commander loadout. |
| American-inspired | [Rank 1](american-rank-1.png) | [Rank 5](american-rank-5.png) | Ranger-green/coyote uniform, plain high-cut helmet and lighter recruit silhouette versus side-rail helmet, command radio, medical pouch and premium organized kit. |

The four family extremes were generated and inspected today. The image-generation daily limit stopped the middle British/American family variants before they could be generated; the existing shared rank 2–4 models remain available as the common progression, and the family-specific middle variants can be added after the limit resets.

These five models map directly to the game’s current `level` range of 1–5. They share the same tactical identity but communicate increasing competence through protection, communications, optics, weapon setup and command equipment.

| NPC level | Rank | Intended visual cues | Model |
|---|---|---|---|
| 1 | Recruit / basic rifleman | Lightest practical kit, simple carbine and minimal communications | [Open rank 1](rank-1-recruit.png) |
| 2 | Trained rifleman | Organized plate carrier, red-dot optic, headset and standard pouches | [Open rank 2](rank-2-trained.png) |
| 3 | Fireteam leader | Shoulder radio, cable, leader tab, magnified optic and extra medical/utility gear | [Open rank 3](rank-3-team-leader.png) |
| 4 | Specialist / veteran assaulter | Reinforced protection, dual communications, breaching tools and suppressed carbine | [Open rank 4](rank-4-specialist.png) |
| 5 | Veteran commander / elite operator | Most refined loadout, command radio, medical kit, map pouch and premium optic package | [Open rank 5](rank-5-commander.png) |

The images are visual targets only. They do not yet replace the game’s low-poly runtime NPC mesh or change NPC behavior.

| # | Style | Example | For | Against |
|---|---|---|---|---|
| 1 | Current look, refined | [Open render](current.png) | Keeps the purple twilight, fog, red visor, blue armor and existing visual language; no major art rework. | The block-built NPC remains somewhat generic, and the dark body can disappear into the twilight fog. |
| 2 | Stylized PBR | [Open render](pbr.png) | Preserves the current lighting and material depth while giving the armor cleaner, more readable color separation. | Requires a careful pass over facade and NPC materials so the world and characters still belong together. |
| 3 | Flat low-poly twilight | [Open render](lowpoly.png) | Cheapest and clearest on phones and in VR; flat faces reinforce the procedural rooftop construction. | Gives up some of the premium PBR feel and depends heavily on disciplined palette and lighting. |
| 4 | Outlined characters | [Open render](outline.png) | Makes enemies, bosses and the player readable against purple fog immediately, especially during jumps and boss fights. | Outline geometry or an extra pass costs performance and can shimmer in VR. |
| 5 | PS2 / Metal Gear-inspired | [Open render](ps2.png) | Fits the existing monospace military HUD, chunky animation and tactical tone; fog naturally supports the era. | Lower-detail shading can be tiring in VR and discards some of the existing material work. |
| 6 | Neon twilight | [Open render](neon.png) | Pushes the game’s existing purple sky into a strong night identity and makes enemies visually memorable. | Bloom and emissive lighting are expensive on mobile, and neon can compete with red hazards and blue checkpoints. |
| 7 | Noir with orange accent | [Open render](noir.png) | Very readable: orange visors and enemy accents stand out while hazards remain red and checkpoints blue. | Dark scenes can be difficult on dim phone screens and lose some of the current sunset atmosphere. |
| 8 | Gritty war-film grade | [Open render](war.png) | Mostly a material/color-grade change, so it can be tested without rebuilding the NPC silhouette. | The muted palette can clash with the brighter HUD and the more playful boss designs. |
| 9 | Pastel vaporwave | [Open render](pastel.png) | Distinctive, approachable and visually strong against the rooftop sky; armor color blocks are easy to recognize. | Softer colors reduce hazard contrast and do not naturally match the tactical military UI. |
| 10 | Graphic silhouette | [Open render](silhouette.png) | Maximum readability and very low rendering cost; ideal for weak devices and high-speed traversal. | It throws away most of the existing PBR and twilight detail, making it the biggest departure. |

## Recommendation for this game

The best fit is **2 + 4**, with **3 as the automatic low-end fallback**:

- Keep the purple-magenta twilight sky, orange sun, fog, red hazards and blue checkpoints.
- Simplify and slightly saturate facade and NPC materials rather than replacing the world.
- Use a warm orange/red enemy visor and restrained warm armor accents so NPCs separate from the purple background without stealing the hazard color.
- Add an optional, carefully tuned character outline only if a VR and low-end performance test confirms it is stable.
- Switch to flat low-poly shading on weaker device profiles, while preserving the same silhouette and gameplay hit zones.

This recommendation is tailored to the repository’s existing procedural boxes, Three.js rendering, phone target and VR path. It improves enemy readability without requiring an architectural split or a replacement character system.

## Re-rendering

From the repository root:

```bash
python3 tools/render_npc_styles.py
```

The renderer uses the local `render.html` scene and writes the ten PNGs in this directory. The source scene is intentionally separate from `index.html` so this comparison does not alter gameplay or production assets.
