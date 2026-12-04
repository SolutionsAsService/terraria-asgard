# DESIGN-LOG: the Asgard site

Brief: a front end for the Asgard Terraria mod, multi-page, static, deploy-ready for Shadw and Vercel. Mode: Adaptive; run type Landing plus Extend, bounded at 2 critic rounds, single-voice (no subagents): **not** an independent panel.
Concept: the Khemet site's component set (frieze of four tiles, cards, grids, a verified/not-verified table) re-skinned for Norse: the same lapis-black ground with gold, a zigzag band, the three structure blueprints and four bosses shown crisp. Every figure (bosses 4, creatures 8, structures 3, chests 17, items 77, sounds 49) is computed from `content/*.json` and re-derived by `tools/check_site.py`.
Pages: Home, Bosses, World (3 structures), Gear (5 armour sets and the item groups), Play (install and what is verified).
R1: rendered the home page at the pane's desktop size: hero tiles complete, all bosses and blueprints visible. R2: not needed, findings did not change.
Not measured: the 375 px mobile layout of this site (the stylesheet is shared with Khemet and Olympia, measured on Olympia); in-game screenshots do not exist. Open: a distinct Norse identity (the look is shared), owner grade. Not deployed (the owner ships).
