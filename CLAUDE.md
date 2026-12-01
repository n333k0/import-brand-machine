# import-brand-machine · working rules

Hub: `index.html` (GitHub Pages, public repo). Brand #1: INU by ikon in `brands/inu-by-ikon/`.
The graphic system lives in `brands/inu-by-ikon/g4/` (g4.py pieces, surreal.py campaign lines, g4.css, fit.js,
build_g4.py page builders + `hub_inject` for the home).

## Before any visual work: load the skill
Use the `inu-design-check` skill (`.claude/skills/inu-design-check/SKILL.md`) for every story, post, poster, hero,
campaign, mockup or brand-kit change. It holds the owner's rules (balance, faces, IG safe zones, flat backgrounds,
logo, colour, mockups, presentation) and the validation pass. The owner is tired of correcting the same things:
read it first, apply it while building, and validate before saying done.

## Non-negotiables (short version; the skill has the detail)
- Balance first. Titles big and on the vertical centre of their space; logo small; logo + title read as one block.
- Text never covers a dog's face; dogs never blurred, never cut by mistake; no fades over heads.
- Instagram stories: lockup below the top safe zone (`LK_TOP`), title right under it, clip in the lower part.
- Flat, even backgrounds only. Never a blurred duplicate of the clip. No dark gradient bands, no shadows.
- Never delete earlier work; new rounds are new versioned pages, and everything also shows on the home.
- Galleries in two columns, four per block.
- Don't spend Higgsfield credits without asking; new photos need the owner's go-ahead.

## Navigation: eight themes, one list
Marca · Campañas · Redes · Fotos y videos · Web y tienda · Negocio · Herramientas · Otras marcas.
`hub/build_sections.py` (THEMES) is the single list: it writes `secciones/<tema>.html` (newest version with a live
preview, older ones as archive), the home's top menu and theme strip, and feeds the sub-page pill via
`hub/build_hub_data.py`. A new page is added to THEMES in its theme/category (newest first) — never as a new menu
link. Then run `python3 hub/build_sections.py && python3 hub/build_hub_data.py`.

## Build and validate
```
python3 brands/inu-by-ikon/g4/build_g4.py      # all g4 pages + home blocks
python3 hub/build_sections.py && python3 hub/build_hub_data.py && python3 hub/check_links.py
```
Then in the browser pane (1500×1100) on each changed page:
`eval(await (await fetch('/tools/balance-check.js?'+Date.now())).text())` and look at screenshots after videos load.
Bump the `?v=` on `g4/g4.css` and `g4/fit.js` when they change (browsers cache them).

## History
The long design session of 2026-11-30 → 2026-12-01 (all corrections that became these rules) is exported as a zip
in the owner's Downloads folder; the rules are already distilled into the skill and into GBrain
(`projects/design-process`, `projects/ways-of-working`).
