# 3D NPC art-style comparison

[Open the neutral realistic enemy-reference catalog](enemy-model-references/README.md) · [Download the realistic critique sheet](enemy-model-references/realistic-critique-grid.png)

The realistic tactical renders are kept in `enemy-model-references/` as reference material only. They are not loaded by `index.html`, are not gameplay assets, and do not change the current low-poly runtime NPCs.

## Enemy model reference policy

This catalog intentionally avoids nationality labels. All renders are treated as enemy model references for the same game faction. The five core rank references are the current visual progression, while the extra endpoint renders are retained as unassigned candidates until a later review assigns them.

- Rank 1: one core reference plus two unassigned candidate variants.
- Rank 2: one core reference.
- Rank 3: one core reference.
- Rank 4: one core reference.
- Rank 5: one core reference plus two unassigned candidate variants.
- One tactical reference match provides the shared equipment and realism target.

The candidate files are deliberately neutral because they have not been approved as rank-specific variants. No reference in this catalog is connected to gameplay yet.

## The ten style studies

These separate style studies are not part of the approved enemy-model catalog. They remain available for comparing rendering directions before any future production art decision.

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

## Recommendation for future production art

The previous style comparison recommended **stylized PBR plus restrained character readability support**, with flat low-poly shading as a low-end fallback. That recommendation remains a future art direction only. The realistic enemy references in the subfolder are not implemented in the game.

## Re-rendering style studies

From the repository root:

```bash
python3 tools/render_npc_styles.py
```

The renderer uses the local `render.html` scene and writes the ten style-study PNGs in this directory. It is separate from `index.html`, so re-rendering the comparison does not alter gameplay.
