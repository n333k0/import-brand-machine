# import-brand-machine · working rules

Hub: `index.html` (GitHub Pages, public repo). Brand #1: INU by ikon in `brands/inu-by-ikon/`.
The graphic system lives in `brands/inu-by-ikon/g4/` (g4.py pieces, surreal.py campaign lines, g4.css, fit.js,
build_g4.py page builders + `hub_inject` for the home).

## Before any visual work: load the skill
Use the `design-check` skill (`.claude/skills/design-check/SKILL.md`) for every story, post, poster, hero,
campaign, mockup, brand-kit, manual or shop change, for EVERY brand (INU, Cositas Lindas Co., the next ones). It holds
the owner's rules (balance, faces, IG safe zones, flat backgrounds, logo, colour, mockups, presentation, and section 9:
shop rules) and the validation pass. The owner is tired of correcting the same things: read it first, apply it while
building, and validate before saying done. Every new correction becomes a rule in the skill and, when measurable, a
check in `tools/shop-check.js` or `tools/balance-check.js`, so it compounds into the next page.

## Non-negotiables (short version; the skill has the detail)
- Balance first. Titles big and on the vertical centre of their space; logo small; logo + title read as one block.
- Text never covers a dog's face; dogs never blurred, never cut by mistake; no fades over heads.
- Instagram stories: lockup below the top safe zone (`LK_TOP`), title right under it, clip in the lower part.
- Flat, even backgrounds only. Never a blurred duplicate of the clip. No dark gradient bands, no shadows.
- Never delete earlier work; new rounds are new versioned pages, and everything also shows on the home.
- Galleries in two columns, four per block.
- Don't spend Higgsfield credits without asking; new photos need the owner's go-ahead.

## Navigation: brand first, then themes (one list)
Brand selector first, only two brands, each in its colour (`BRANDS` in `hub/build_sections.py`); each brand keeps
its own studies and research. **INU by ikon** (lila): Marca · Campañas · Redes · Fotos y videos · Web y tienda (Webs,
Heroes, Piezas sueltas) · Negocio · Herramientas · Próximas marcas. **Cositas Lindas Co.** (rosa): Estudio de mercado
(first) · Tienda · Redes y newsletter · Marca. There is no separate "Estudio" brand (owner 2026-12-02). After picking a brand the home
menu, the `secciones/` pages and the sub-page pill (`hub/nav.js`) show only that brand's themes. `THEMES` is the
single list of pages: it writes `secciones/<tema>.html` (newest version with a live preview, older ones as archive),
the home's top menu, theme strip and gallery rows, and feeds the pill via `hub/build_hub_data.py`. A new page goes
into THEMES in its theme/category (newest first) — never as a new menu link; a new brand = a BRANDS entry with its
colour plus its themes. Then run `python3 hub/build_sections.py && python3 hub/build_hub_data.py`.

## Building a web: load the theme skill
For any new web / shop / landing (any brand), load `brand-machine-web` (`.claude/skills/brand-machine-web/SKILL.md`):
intake (real photos only, every colour), the floor every web reaches, the piece library (Cositas + INU), a fresh
variation each time (logged in the skill), campaign + Instagram from the same input, validation, compounding.

## What the machine is for, and the base theme
The owner sends a product link + photos, or a Pinterest board / ideas, and the machine makes everything together: the
web (shop), the campaigns and the Instagram posts/stories, under one brand. Each web is a "theme"; themes vary in look,
but every one starts at the level of the Cositas Lindas Co. shop (`brands/cositas-lindas-co/build_site.py`,
`site/clc.css`, `site/clc.js`), which is the BASE. A new web is never simpler than that. It always includes:
announcement strip with the brand symbol; header that shrinks into a floating pill and moves up when the strip leaves;
logo centred on the buttons by its letters; cart with a centred count; animated phone menu (burger → X, links stagger
in, Instagram + Contacto); selling hero (big price, struck price, discount chip, payments, stars + reviews); floating
buy pill always visible; WhatsApp button; purchase toasts with faces; product grid with colours; lazy word strip with
inertia; manifesto that lights up as you read; reviews; FAQ and a specs card; club/newsletter; closing video;
footer; product and cart pages; share image; Brand Machine tab. Then `tools/shop-check.js` at 1500/390/375 = 0 issues,
and the skill's section 9 by eye. Campaigns and posts for the same brand follow the skill's sections 1–8.

## Build and validate
```
python3 brands/inu-by-ikon/g4/build_g4.py      # all g4 pages + home blocks
python3 hub/build_sections.py && python3 hub/build_hub_data.py && python3 hub/check_links.py
```
Then in the browser pane (1500×1100) on each changed page:
`eval(await (await fetch('/tools/balance-check.js?'+Date.now())).text())` and look at screenshots after videos load.
Bump the `?v=` on `g4/g4.css` and `g4/fit.js` when they change (browsers cache them).
Presentation/case pages: also `tools/case-check.js` in the page (1500/390/375, 0 issues) and `python3 tools/edge-check.py <page>`.
Shops (any brand): also run `eval(await (await fetch('/tools/shop-check.js?'+Date.now())).text())` at 1500, 390 and
375 px on home, product and cart; zero issues. Cositas Lindas Co.: `cd brands/cositas-lindas-co && python3 build_site.py`
(writes the shop and the manual; bump `V` when `site/clc.css` or `site/clc.js` change).

## Web animada (GSAP)
`brands/inu-by-ikon/web/anim.css` + `web/anim.js` are the shared styles and motion; `g4/build_web.py` (PAGES) writes
`web-animada-v001…v019.html` (v16–v19 are full shops, v19 focused on leashes): one story site (preloader, hero, manifesto, big clip, photo-only gallery, product stack,
ten colour bands, steps, word stream, closing) with a different cover each. `web-animada-v000-borrador.html` is the first draft, kept as archive.
Inner pages (`g4/build_web_shop.py`, run by build_web.py): `web-tienda.html`, `web-producto-<slug>.html` (CATALOG), `web-carrito.html`
(cart in localStorage, demo, nothing charged), `web-ayuda.html`. Every header link, card, button and footer link of every version must land on
one of them (link check in the build notes); inner pages carry the versions menu (`vers`, lilac, never the colour of the block above).
Add a version = add a dict to PAGES, add it to THEMES (`web` → `webs`), rebuild. Check a section without the
preloader with `?at=.selector&dy=px`. The browser pane throttles animation when hidden: reveals can look half-done there.
Installed for web work (user scope): Taste (`design-taste-frontend`), Impeccable, Emil Kowalski's skills (`animate`,
`review-animations`, `improve-animations`, `emil-design-eng`, `break-ui`), Figma MCP, Playwright MCP, annnimate MCP
(needs the owner's sign-in; only one free component is public, the 21-pack needs an email — ask first).

## Open items (as of 2026-12-01, end of the long session)
Owner's notes not done yet — start here in a new conversation:
-1. LANDING PAGES (owner, very last request): improve `landing-pages-v001.html` (in every hero the square on the right
   touches the block below / a red band shows) and build web versions with those designs; "Patitas de domingo" is a
   favourite: its hero should grow as you scroll. Also still to check by eye, top to bottom, desktop and 375 px: all
   13 web-animada versions (only heroes of v1, v2, v7, v10 and shop/colours/closing of v2 were seen).
0. MERGE PAGES (owner, last request): fewer pages, not just fewer links. One real page per kind with everything inside:
   stories v1+v2+v3 in one page, feeds v1+v2+v3 in one, heroes v1–v4 in one, campaigns in one, brand kits in one,
   videos in one. Keep every piece (nothing deleted), newest first, old file names redirecting to the merged page.
   Today `secciones/*.html` only links to the separate versions with a preview.
   Also from that message: in phone mockups fill any empty space left under the content; the round badge must always
   step a little onto the title (done in `m_story`, check the other recipes); home "Todo lo que exploramos" is now long
   rows with hand-picked thumbnails (`ROW_THUMBS` in `hub/build_sections.py`) — keep thumbnails good and well cropped.
1. `campanas-v003.html` (built by `v3_build.py` / `fotos-v3/build_v3.py`) has many errors: a different/misaligned logo in
   places, the street/bus-stop mockup looks bad, the poster wall repeats the same poster, some text unreadable, dogs out
   of frame in some video crops. Review the whole page with the skill; make a new version rather than patching blindly.
2. Home "Todo lo que exploramos" (`hub/build_sections.py write_home_gallery`, crops in `hub/shots/`): covers are cropped
   carelessly. Pick better crops per page (hand-pick boxes or re-shoot with `tools/_work/shot-runner.html` + `tools/shots.py`).
3. Web animada: owner disliked v001 (pug wheel, text-over-photo slider, "diez colores"). v002–v009 answer that but were
   only spot-checked on desktop (heroes of v2, v4, v6; big clip; colours mid-animation). Check every version top to
   bottom on desktop and 375 px, run `review-animations`, add more annnimate-style pieces, keep the logo pill visible.
4. Heroes v1–v3: split-panel titles were enlarged and centred globally; check every hero for overflow; "Capota baja"
   should be two lines on mobile.
5. Stationery / tissue-paper mockups and street mockups need regenerating in the pastel palette with a tight lockup:
   needs Higgsfield credits (0.68 left) and the owner's go-ahead.
6. "orejas al viento" mobile hero in `heroes-v004.html`: lockup close to the title, not checked by eye.

## History
The long design session of 2026-11-30 → 2026-12-01 (all corrections that became these rules) is exported as a zip
in the owner's Downloads folder; the rules are already distilled into the skill and into GBrain
(`projects/design-process`, `projects/ways-of-working`).
