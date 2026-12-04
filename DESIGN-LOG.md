# DESIGN-LOG: the Asgard site

Brief: a front end for the Asgard Terraria mod, multi-page, static, deploy-ready for Shadw and Vercel. Mode: Adaptive; run type Landing plus Extend, bounded at 2 critic rounds, single-voice (no subagents): **not** an independent panel.
Concept: the Khemet site's component set (frieze of four tiles, cards, grids, a verified/not-verified table) re-skinned for Norse: the same lapis-black ground with gold, a zigzag band, the three structure blueprints and four bosses shown crisp. Every figure (bosses 4, creatures 8, structures 3, chests 17, items 77, sounds 49) is computed from `content/*.json` and re-derived by `tools/check_site.py`.
Pages: Home, Bosses, World (3 structures), Gear (5 armour sets and the item groups), Play (install and what is verified).
R1: rendered the home page at the pane's desktop size: hero tiles complete, all bosses and blueprints visible. R2: not needed, findings did not change.
Not measured: the 375 px mobile layout of this site (the stylesheet is shared with Khemet and Olympia, measured on Olympia); in-game screenshots do not exist. Open: a distinct Norse identity (the look is shared), owner grade. Not deployed (the owner ships).

## Update 2026-12-04: Norse theme (DADA, Polish, single voice)
Mode Adaptive, run type Polish; bounded to two rounds, no independent panel (one author, seats in turn): S2 and S3 not met.
- **Breaker (escalate, not new device):** the Khemet look is replaced for Asgard: soot ground (#0e0d0c), bone type, rune-red ink (#e0654a), glacier blue; a carved-rune band under the header; stencil headings with an offset red shadow and a rune line; pinned panels rotated up to 0.6 degrees with a bone strip on the left edge and hard black shadows. Rotation is removed on narrow screens and under `prefers-reduced-motion`.
- **Fixed:** the double-encoded names in the data ("NidhÃ¶gg", "JÃ¶tunn") that showed in alt text and in game; now "Nidhögg", "Jötunn".
- **Added:** a Listen section linking to the music library; the boss-theme count is a computed figure checked by `check_site.py`.
- **Measured after the last edit:** 375 x 812: frieze bottom at 786 px (fold 812), no sideways scroll (scrollWidth 375). 1280 x 800 home viewed in the pane: all four tiles complete.
- Not done: contrast ratios measured for every pair (only the rune red on soot was computed by hand, about 5.7:1), dark/light switch, independent critics.
