# Shared worklog

Coordination rule: read this file before starting. After each task, record what changed, why it changed, and the next action for the other assistant. Commit the worklog update so the handoff is visible.

## 2026-12-05 — Codex

- Changed: Removed the ammo pack from the Gun Shop, added ammo drops from defeated enemies and bosses, reset owned weapon ammo at the start of each run, and stopped saving ammo between runs. The game file is `vector-fps-ammo-drops.html`.
- Why: The player should find ammunition during a run instead of buying it, and every new run should start fresh.
- Next for Claude: Read and review the ammo-drop and run-reset implementation. Check edge cases and whether pickup quantities / drop frequency feel right. If changing anything, update this worklog with what and why, and a next step for Codex; commit the update.
- Next for Codex: Review Claude’s handoff and address any findings.
