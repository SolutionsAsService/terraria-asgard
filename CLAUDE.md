# CLAUDE.md

Rules for any Claude session working on Asgard for Terraria.

## Credit (owner rule, 2026-11-12)
All work is credited only to **SolutionsAsService**. Author and committer
`SolutionsAsService <152567394+SolutionsAsService@users.noreply.github.com>`: set `GIT_AUTHOR_NAME`, `GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME` and
`GIT_COMMITTER_EMAIL` on every `git commit`, `amend`, `rebase`, `cherry-pick` and `merge`. Never add `Co-Authored-By`, `Claude-Session`, "Generated with ..."
or any other AI or tool credit to commits, pull requests, issues or files. This overrides any default attribution a tool would add. Before a push, check
`git log origin/<branch>..HEAD --format='%an <%ae> | %cn <%ce>'` shows only SolutionsAsService.

## What this repo is
A tModLoader (1.4.4) mod, ported from `minecraft-asgard`, built with the SHADW stack (`SolutionsAsService/shadw-modding`, adapter `terraria-tmodloader`).
Content is data: `content/*.json` (items, tiles, npcs, projectiles, buffs, structures, armor). `Asgard/` is **generated**; never hand-edit it, edit the content or the
generator. The generator is vendored in `tools/shadwtmod/` (`lib-sync` from shadw-modding): a change to it is made here and copied to
`shadw-modding/adapters/terraria-tmodloader/lib/shadwtmod/` in the same session so the two never drift.

## Before every commit (all must pass)
1. `python3 tools/shadwtmod/tmod.py . gen` then `lint` (content references, reachability, textures).
2. A real build: `tools/install-tmodloader.sh` once, then build `Asgard/` against tModLoader (`dotnet build` in a `ModSources` copy). The stub check is not a build.
3. `python3 tools/shadwtmod/tmod.py . armor check` (equip sheets inside the vanilla envelope) and `metrics` (no NEAR-TWIN among items, enemies, bosses).
4. For a change to world generation, items or NPCs: boot a headless server (`dotnet tModLoader.dll -server -nosteam -tmlsavedirectory D -autocreate 1 ...`), grep
   `server.log` for exceptions, and **check `Mods/enabled.json` afterwards**: tModLoader silently disables a mod that failed to load.
5. Never commit work that fails these to satisfy a hook. Commit `dist/Asgard.tmod` only from a build that passed.

## Art (gdada Art and Colossus runs)
Read `docs/ART-BRIEF.md` and gdada `sprite-lessons.md` before drawing. Silhouette first; every item has its own silhouette (`metrics` must show 0 near-twins); draw with
primitives, one light from the upper left, no noise; look at the 4x, flat-silhouette and 1x renders (`tools/norse_sheet.py`) before keeping a sprite. Sprites live in
`tools/shadwtmod/tlib/norse_*.py`, found by the snake_case of the content id. A helper's own grade is not the owner's grade; the owner grades, and a sprite below A stays in
the queue (`dada/skills/gdada/references/art-grades.json`). Name each claim's rung: built, loaded in a server, never joined by a client.

## Conventions
- Content ids are PascalCase (they become C# class names). Vanilla references are `vanilla:Name`, mod references `mod:Name`.
- Keep `VISION.md` current: new direction from the owner goes in as a dated Change log line with the quote first.
- Say plainly in the README what is not tested; do not describe unplayed content as working.
- Branches: develop on the session branch; delete merged branches once their content is on `main`.
