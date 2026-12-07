---
name: design-check
description: Design rules and the validation pass for every Brand Machine brand (INU by ikon, Cositas Lindas Co. and the next ones) — graphic pieces (stories, posts, posters, web heroes, campaigns, brand kit, brand manuals) and selling shops (home, product, cart). Use before delivering or publishing any visual piece in this repo, and whenever the owner asks to review, validate, balance or fix compositions. Covers composition and balance, type placement, faces, Instagram safe zones, backgrounds and video edges, logo use, colour, mockups and how the presentation is organised.
---

# INU design check

The owner reviews every piece by eye and has corrected the same kinds of problems many times. These are the rules
those corrections add up to. Apply them while building, then run the validation pass below before saying anything
is done. Balance and composition come first: every piece should feel as settled as the Pinterest references
(board "INU by Ikon", read through `https://widgets.pinterest.com/v3/pidgets/boards/LePsychonaut/inu-by-ikon/pins/`).

## 1. Composition and balance
- Every piece is balanced: equal margins, symmetric weight, no big empty band at the top or bottom, nothing parked
  in a corner by accident. If one side is heavy, the other side gets a counterweight.
- Big titles sit on the vertical centre of the piece or of the free space they live in, never stuck to the top.
- Centred layouts are fully centred: dog centred, title centred, button centred.
- Split layouts: one word each side of the dog, same size, same line, on the vertical centre. The small line and the
  button go bottom centre, the line right above the button.
- Stacked layouts: dog moved to one side, title stacked on the other, centred vertically, line and button under it.
- Margins: text keeps at least 4% of the piece width from every edge. Words never touch or run off the edge.
- Interlineado: rounded face tight (0.70), condensed lines with a little air (0.92) so they never touch; story
  sentences in Anton about 1.04.
- Logo and title read as one composition: the same small gap under the lockup in every piece (a bit more for faces
  with tall caps like Jost/Futura). The title is big, the lockup stays small.
- Round badges sit at the right and step a little onto the last line of the title (owner's later correction), never
  stranded at the bottom and never over a face.
- Letters are never clipped: any reveal mask or `overflow:hidden` around type leaves room for accents and descenders
  (p, j, g, q, y); check lowercase titles in every font. The owner had to repeat this (RASA proposal, 2026-12-07:
  "Thank you", "A ×", a rolling "12"), so it is a hard rule for every page with motion:
  - Word masks clip only up and down (`overflow-x:visible; overflow-y:clip`), never the sides: tight negative
    tracking makes the first and last letters overhang their box. Pad the mask about .12em above and .26em below,
    with matching negative margins, and start the hidden word far enough down (translateY ~150%) that it hides.
  - Digit rolls (odometer numbers): each digit window is taller than the glyph (about 1.3em), clips only vertically,
    and lands on the right digit. No `span` rule from the parent may change the digits' size (a "12" shrank to 5 px
    wide because `.big span` hit the roll).
  - Block reveals with `clip-path: inset()` end with negative insets on every side, so text wider than its box is
    never cut once shown.
  - Run `tools/clip-check.js` after the reveals settle, at desktop and 375 px, on every plate or section:
    zero findings before delivering.
- Neighbouring blocks never share a background colour (`check()` in `g4/build_web.py`).
- Sales pages are e-commerce first: the third block shows every product with price; the header pill is long, with the
  lockup well apart from the links; closing blocks have a big dog (centred, or text left and dog right).
- When a title does not fit, make it smaller or split it in two lines; never let it crowd the lockup or the dog.

## 2. Dogs and faces
- Text never covers a dog's face. If the head is high, the title goes in the free space below or above it; if the
  dog is low, the title goes above, centred in the free wall.
- Dogs are never cut by the frame in a way that looks like a mistake (cut-outs that end mid-air, heads clipped).
  A clip or photo block keeps the clip's own shape so the dog is whole.
- Dogs in close-up zooms should not be so big that the top of the head falls under a fade.
- Never blur the dog. No fades over heads.

- The product must be seen: whenever a dog photo or clip is placed, the collar, leash or harness it wears stays fully
  visible — not cropped by the frame, not below the first screen, not under a bar, button, badge or text.

## 3. Backgrounds, clips and edges
- Backgrounds are flat and even. Never use a blurred duplicate of the clip or photo as a background.
- A clip on a wall: the wall copies the clip's edge colour (wall plates from `tools/cutout/plates.py`), so the edge
  disappears; any fade is short and only over empty studio wall.
- Or show the clip whole inside a rounded block of its own shape, next to a title block of another colour.
- Cut-out dogs sit on the colour of their own photo (`brands/inu-by-ikon/cutouts/bg.json`), so no halo shows. This is
  a hard rule everywhere (web closings, streams, stickers): never a cut-out on a foreign colour; if the colour must
  differ, use the uncut photo (e.g. a round photo chip) instead.
- Prefer creative studio photos on flat colour. No fake city or street AI photos.
- No dark gradient bands or scrims behind text. If a photo is too light for white text, darken the whole photo evenly.

## 4. Logo
- The INU by ikon lockup is always legible: white by default, no shadow, no glow.
- On photos and mockups it stays small and breathes, like the reference mockups (small lockup, tiny corner labels).
- In 9:16 stories the lockup sits below the Instagram top safe zone (about 250 px of 1920, plus air: `LK_TOP = 28cqw`) and the
  title starts right under it, sized to the space left above the dog (the clip sits in the lower two thirds and goes
  smaller or lower when the dog is tall). Keep the bottom 250 px free of anything important except the button or line.
- In flash and photo-led stories the lockup can go bottom centre, a little bigger.

## 5. Type and colour
- Faces in use: Anton (condensed titles), Bagel Fat One (round, playful), Archivo Black, Jost 800 (Futura-like),
  Instrument Serif (editorial, "Small Details / Big Style"), Poppins for text.
- Colour pairs should be intentional and dissonant-but-good (cream + pink, cobalt + cream, plum + lime, lilac + plum).
  Avoid combinations that read as something else (blue + yellow reads Boca Juniors) and loud pink next to them.
- Watch the colour grading of the references: warm, saturated studio light.
- No white text in black boxes over photos.
- No pure white anywhere in INU pieces: text, buttons and logos over photos or colour use the cream `#FBEAD0` (the menu's
  colour); cards on a cream page use `#FFF7E8`. `no_white()` in `g4/build_web.py` stops the build if white slips in.

## 6. Stories and mockups
- Story mockups: corners only slightly rounded so the Instagram progress bars are not cut; the phone frame with the
  dynamic island is welcome.
- Story trios sit on a colour field that contrasts with the first story.
- Brand kits look like award-winning Behance identity cases with photographic mockups. No code-drawn tees, caps or
  billboards; no odd details (a spinning badge on a t-shirt).

- Never a drawn or illustrated product (code-drawn mirror, flip clock or any other SVG of the product) anywhere on the
  site: kits, stories, headers, reservation pages, mails. Products are always real or supplier photos (owner, 2026-12-03,
  asked four times). Before delivering, grep for drawn-product classes (`<svg class="drw`): zero.
- Stacked blocks always keep air between them (mail blocks, cards, bands): never two coloured, rounded blocks touching.
  Run `tools/gap-check.js` on every changed page at 1500 and 390: zero issues (owner, 2026-12-03).
- Text never sits over a face, including faces in mirror reflections inside product photos.

## 7. Presentation
- Never delete earlier work: new rounds are new versioned pages.
- Keep it unified: every new page also shows on the home (`index.html`, rebuilt by `g4/build_g4.py hub_inject`) and
  wherever it belongs (web heroes next to the other websites).
- Long galleries go in two columns, four per block, so the page does not get endless.
- Navigation is eight themes (Marca, Campañas, Redes, Fotos y videos, Web y tienda, Negocio, Herramientas, Otras marcas).
  New pages go into `THEMES` in `hub/build_sections.py` (newest first in their category), never as extra menu links.

## 8. Phones: the logic behind the owner's mobile corrections (apply it alone, he should not have to repeat it)
Check every hero and closing at 390×844 and 375×667, with the presentation bar (Brand Machine pill, ~90 px at the bottom)
and the WhatsApp button on screen. The rules come from many corrections (v7, v10–v13, v16–v19):
- Whole dog, whole product. Nothing important is cut by the screen edge or hidden behind the bottom bar; if the dog or
  the rope stack sits glued to the bottom, raise the clip (and shrink it if needed) so it ends above the bar.
- Title + line + button are ONE package. It sits centred vertically in the free space between the menu and the dog's
  head (or the photo), with air on both sides; never glued under the menu, never touching ears.
- Never over a face or a collar. If the centre is a face, the package moves to the free wall, or the photo/clip moves.
- Photo-and-text heroes on phones: photo first, from the very top edge (behind the menu, no colour bar above it),
  text below.
- Titles stay big. Desktop rules written later must not shrink phone titles: measure every hero and closing title
  (none under ~11vw). A title either fits on one line at a good size, or it breaks into lines and gets bigger;
  its width should talk to the width of the sentences under it.
- Sentences never leave a word alone at the bottom: break at the sentence end (". "), else the comma; the small hero
  line goes in two centred lines on phones.
- Clear air between a title and its line (about a third of the title's size).
- Clip edges melt into the wall (short fade above the head, never over it); studio clips never show their black bars
  (crop with videos/bg.json; scan all versions with the bar check).
- Every button visible above the bar.
- Grids on phones need judgement: two columns are good while names, prices and buttons fit (product names on one
  line, price under the name); when two columns break words into three lines or squeeze buttons (e.g. the big
  best-seller cards), go to one column. A "Ver todo" link goes under the products, centred, like the other buttons.
- Section headers on phones stack: title first, its sentence under it, never squeezed side by side.
- Long manifesto paragraphs: no huge empty space above and below (about 15vh desktop, 9vh phones).
- Floating buttons: WhatsApp with the same space below as on its right; the presentation tab at the same height.

## 9. Shops of every Brand Machine brand (rules from the Cositas Lindas Co. rounds, 2026-12-02)
These apply to any new shop or landing, whatever the brand. `tools/shop-check.js` measures most of them; the rest are
checked by eye. Reference build: `brands/cositas-lindas-co/build_site.py` + `site/clc.css` + `site/clc.js`.
- Selling first: price big on the first screen, struck list price, discount chip, payment options and stars + review
  count right by it. Payment options must jump out WITHOUT taking room: two coloured one-line pills under the price, in the hero AND
  the buy box ("3 cuotas sin interés de $X" as a green pill, "$Y por transferencia" as plain text next to it, no pill),
  side by side on desktop,
  wrapping centred on phones. Tall boxes were tried and squeezed the hero: never stack big payment cards.
- The manifesto ends with a signature, not a second logo: brand symbol spinning and sliding through the brand colours
  + the logo at about 1.5rem, well apart from the text (40–80 px).
- Product with colours = marketplace gallery: picking a colour swaps the main photo and the first thumbnails to the
  product in that colour; the cart shows each item in its colour too. ONLY with real photos of each colour (supplier,
  other sellers of the same model). Never tinted or recoloured cut-outs (rejected 2026-12-02): if a colour has no
  real photo, the gallery stays on the real photos and you ask the owner for the supplier's colour photos.
- Gallery order: the box shot (product + box + what comes inside) is the FIRST photo, then the plain product, then clips.
- Never repeat a photo across blocks: the hero/gallery photo does not come back in the gift or closing block. Gift and
  closing blocks take lifestyle photos (people using the product; Cositas: the tea lady and the hair-dryer lady, 4:5,
  faces in frame). On desktop a photo next to a text block is square (as tall as wide), never taller, so the colour
  block beside it doesn't stretch into empty space; the closing photo is horizontal (3:2) on desktop, portrait 4:5
  only on phones.
- Closing block on desktop: text left-aligned on the left (title, line, button), square photo on the right; phones
  stack it centred.
- Phone buy box: the payment pills follow the text alignment (left in the buy box; centred only in a centred hero).
- Cart with products: the list sits on the same yellow block as the empty cart (cream item cards on it), hugging the
  items on desktop; the quantity stepper is compact (− n + evenly spaced), never stretched across the card.
- Phone menu: links centred horizontally and vertically; Instagram and Contacto as plain black words (no bubbles),
  centred and pinned near the bottom with margin.
- Floating buy pill on desktop (>900 px) appears only once the hero price (or the buy-box price) has scrolled out of
  view; until then the purchase toasts sit at the pill's height and glide up above it when it appears. On phones the
  pill is always on (phones show little at once). `shop-check.js` measures both.
- The floating buy pill carries a thin, subtle light stroke (1px, ~20% cream, inset) so it still reads over the black
  footer at the bottom of the page.
- Clips: no short loops (under ~3 s) and no two clips of the same scene (the finger pressing the keys was cut on
  2026-12-02). A detail block can use a close-up without hands instead.
- The page reads as the real shop: no "tienda de ejemplo / de muestra" notes in footer, reviews or cart.
- No label "Manifiesto" on the manifesto; on desktop its text is centred and balanced (no lonely last word).
- Product specs ("todo sobre…") inverted: black block, cream text, yellow labels.
- Cart on desktop: the left block is as tall as the summary; an empty cart is a coloured (yellow) block, not white;
  the small notes under the pay button are centred and balanced (no word alone on the last line).
- The big word strip keeps generous air (about 190 px tall on phones for two rows); don't squeeze it. Rating line on phones: centred, in two lines (stars + reviews, then the waiting-list line).
- Floating buy pill (photo, price, struck price, "Comprar"): only on PRODUCT pages (a home that shows every product has
  none; owner 2026-12-02, `shop-check.js` flags it). There it is ALWAYS visible from the start (not only after the price
  leaves the screen), except on the cart page. Plain dark, no light ring. The "18% off" chip shows only where it fits
  (hidden under 480 px); nothing may spill out of the pill at 375 px. It never touches the WhatsApp button.
  On desktop (≥1100 px) it sits centred at the bottom (same middle line as WhatsApp) and also carries the
  instalments (green chip) and the transfer price (blue chip); purchase toasts then float above it, never under it.
  Tapping it lands where you buy: on phones the price sits just under the header pill, with colours and "Agregar al
  carrito" on screen; on desktop the whole buy box under the pill. Measure with offsetTop (rise-in transforms lie).
- Header: on phones the same air above the buttons, between cart and burger, and below them (8 px in Cositas); cart and
  burger the same height; the cart count optically centred in its circle; the logo as big as the space allows without
  touching the cart. When the header turns into the floating pill and the announcement bar leaves, the pill moves up.
- The header logo's letters (cap height, not its line box) sit on the vertical middle of the cart/burger buttons, in
  every state (phone, desktop, floating pill). Fonts with deep descender metrics (League Spartan) sit high: nudge the
  wordmark down (Cositas: `.hd .logo-w{position:relative;top:.11em}`). Check with pixels, not boxes: screenshot, find
  the first and last dark rows of the first capital, compare its middle with the button's middle (±1 px).
- Logo kerning: only the pairs the owner names (in Cositas: the C closer to the o, -.085em); never touch the rest.
- Phone menu: the burger turns into an X with an animation; links come in one after the other (stagger with `--i`);
  Instagram and Contacto pills at the end; no WhatsApp button inside the menu.
- Brand Machine tab: near-black, on the vertical middle of the left edge, on every page, at its normal size (never shrink it).
- Spacing: the gap between two stacked card blocks (hero card → next block) equals the side margin; every coloured
  section has the same air above and below its content; a full-width closing photo/video has the same coloured margin
  under it as on its sides.
- Hovers change colour only; buttons never lift.
- Text: cream (never pure white) on dark buttons; `text-wrap:balance` on short lines so no word is left alone;
  `white-space:nowrap` on units that must not break (USB-C, prices); the hero title and its line close together.
- Copy is playful and specific to the product (e.g. "se carga como hoy, se siente como los 80"), never a spec sheet.
- Scrolling strips never show a gap (at least two screens of content). Big word strips that move with the scroll
  are lazy: they chase the scroll with inertia (lerp ≈ .045 per frame) and glide to a soft stop, never rigid 1:1.
- Specs ("todo sobre…") on phones: one centred column, the table as a card, never two cramped columns.
- Social-proof toasts carry a real-looking face photo (generated, cropped round) next to the name and city.
- Badges ("nuevo nuevito") big enough to breathe; decorative symbols next to text (manifesto flower) stay small.
- Brighter brand yellow when it looks dull; the share image (`og.jpg`) is re-shot whenever colours or the logo change,
  with a `?v=` bump in the meta tag.
- Different link, different thumbnail (owner, 2026-12-02): every page that can be shared has its OWN share card
  (1200×630) that says what that page is: home, each product, research, manual. Same family (logo top left, colour panel,
  big balanced title, one line, photo right, flower badge), a different colour and photo each. Cositas: `og.py` writes
  `media/og/<slug>.jpg`; `head(title, desc, og, alt)` picks it. A new page gets a new card before it is shared.
- Mockups in brand manuals: photographic blank photos (Codex image generation), the real logo composited on top.
- Code: page JS lives in one scope, so every block uses unique names or its own IIFE (name clashes silently killed
  the word strip); bump the cache version (`V` in the builder) whenever the CSS or JS changes, then rebuild.

- Multi-product home (owner, 2026-12-02): a selling slider on top (3–5 slides: the range with its lowest price, the combo,
  a gift/product spotlight), MIXING slide types: coloured panel + rounded photos; a creative photo filling the whole
  rounded slide with the text on its free wall; the same with the text in a cream card. Arrows + dots float at the
  bottom centre of the slider, above where the purchase notes come in (phones: at the bottom of the photo, with no
  price sticker under them); autoplay keeps going and picks up again a few seconds after you touch it.
  Hero titles in TWO lines on desktop (shrink until they fit; never three lines or clipped at the top); phones may stack big.
- Slider timing (owner's call, 2026-12-02): 5 s per slide (3 s and 4 s felt too fast), ALWAYS; touching an
  arrow or swiping only restarts the 5 s, it never stops the slider. Arrow hover: black circle, cream arrow (no yellow).
- Calm colour (owner, 2026-12-02: "menos cambalache"): big content cards in light boxes (reviews on papel with a hairline);
  the colour goes to SMALL pieces (the four benefits: envío, cuotas, 10% off, cambios). Payment pills (cuotas,
  transferencia): "3 cuotas sin interés" KEEPS its green pill (the owner likes that colour); "$X por transferencia" is TEXT
  ONLY, no fill, no outline, no circle, in the colour of where it sits (black on yellow, cream on the dark bar).
  Text cards over photos use a pair already in the site (light lilac #C9B3E2 + black), not a new loud mix. Combos: soft
  tints (lilac, sky, peach) with photos of the three cositas.
- Spacing between a block and a full-width band (purple word strip, dark manifesto) = the side margin (--g), measured.
- Sliders loop forward: after the last slide comes the first, moving forward (copy of the first slide at the end,
  then an invisible jump), never scrolling back through every slide (owner, 2026-12-02).
- Every "Comprar" button that goes to the buy page from ANOTHER page links to the page itself (no `#comprar` anchor): the
  buy page always opens at the very top, with the price and photo on the first screen (owner, 2026-12-02).
- "$X por transferencia" is a bit bigger than the cuotas pill text (about 1.2rem vs ~1rem). Secondary offers such as
  "Llevate 2 con 15% off" are plain text: no capsule, no outline, underline only on hover.
- The benefits row (envío gratis, 3 cuotas, 10% off, cambios; black tiles) ALWAYS sits right under the reviews ("lo que dicen
  en casa"), on every page that has both, one side margin below the review cards (owner, 2026-12-02).
- Product with a landing AND a buy page: the landing tells the story (hero, details, "chiquito y poderoso", colours,
  manifesto, lifestyle photos, reviews, FAQ, closing, más cositas) and has NO buy box: every buy button goes to the buy
  page. The buy page is for buying: buy box, details, specs, reviews, ficha, más cositas; no word strip, no "lo que viene".
  Phones: the photo (4:3) AND its text box fit on the first screen of a 390×844 phone, with the arrows + dots under
  both (the slider is the pair, not only the photo); buttons side by side, the long line hidden when a price is there.
- Title size per slide, by its words: short lines ("armá / tu combo") go much bigger than long ones. Every title gets it.
- BALANCED LINE BREAKS, always, without being asked (owner, 2026-12-02, "son reglas claves de la fábrica"): break a
  title where both lines come out about the same length, then size it up. "aire lindo a / precio de bazar", never
  "aire lindo / a precio de bazar". Phones may use a different break (with `.dk`/`.mo` spans). Measure the lines.
- A small prefix next to a big price ("desde") sits on the vertical middle of the digits (measured on the ink, ±1 px),
  never on the baseline.
- Favourites row: "Cosita Nº 1" and "Cosita Nº 2" side by side, each its own colour, small square photo, a one-word badge
  ("favorito", not "el favorito") big enough that the flower doesn't look squashed.
- A photo inside a coloured block keeps the SAME margin on every side it touches (left = top = bottom): stretch the
  photo to the block's height instead of a fixed square that leaves more air above and below. Measure with boxes.
  Product photos in these spots are square with no white strips (pick another photo rather than crop a catalog trio).
- The struck list price next to a big price sits on the vertical middle of the big digits (ink, ±1 px), like "desde".
- Empty states and side cards ("tu carrito está vacío", "¿cuál es el tuyo?"): the title is big, about the size of a
  section title, in two balanced lines; its line right under it; the button at the bottom. Never a small title floating
  in a big empty block. Buttons say what you do ("Elegir color", not "Elegir").
- A creative photo used in the slider doesn't come back lower on the page (swap the gift/closing photo).
- Every photo tile and card is rounded (a CSS variable named like the radius must never be reused for a rotation).
  Price stickers on photos are flat circles in a brand colour, no white stroke.
- Product cards all look the same: no background colour per product. Five products go in one row on desktop (smaller
  cards, price under the name); on phones they become a row you swipe.
- Use the sharpest photo available for the first screen; a low-res catalog photo goes small (e.g. the favourite block
  is one block with a small square photo, not half the screen). Never a catalog collage with white gutters as one photo
  unless it is meant as a grid.
- Closing line of a multi-product home: "llevate una cosita linda" style (the brand's object), not one product.

## Validation pass (always, before delivering)
1. Build: `python3 brands/inu-by-ikon/g4/build_g4.py`, then `python3 hub/build_hub_data.py` and
   `python3 hub/check_links.py` (0 broken, 0 unlinked).
2. Open each changed page in the browser pane at 1500×1100 and run the balance check in the page:
   `eval(await (await fetch('/tools/balance-check.js?'+Date.now())).text())`. It reports text off the margins,
   split words of different size or not on one line, hero titles off the vertical centre, and text blocks that
   overlap. Fix every real finding; a "crowd" between the lockup and a title right under it can be intended.
2b. Shops and landings (any brand): run the shop check on every shop page at 1500×1100, 390×844 and 375×667:
   `eval(await (await fetch('/tools/shop-check.js?'+Date.now())).text())` → `{issues, info}`. Zero issues before
   delivering. When the owner corrects something new, add the rule to section 9 AND a measurement to
   `tools/shop-check.js`, so it can't happen again on the next page.
2c. Any page with motion or masks (any brand): force every reveal to its end state, then run
   `eval(await (await fetch('/tools/clip-check.js?'+Date.now())).text())` on each section at 1440×900 and 375 px.
   It lists text cut by an `overflow`/`clip-path` box, text wider than its own box, and digit rolls that did not land.
   Zero findings before delivering.
3. In every hero and every piece with a dog, look for the product first: is the collar, leash or harness fully visible at
   1440×900 and at 375 px, with the page's bars and menus on screen? If not, re-frame before anything else.
3b. Screenshot every changed section after the videos and lazy images have loaded (wait a few seconds) and check by
   eye what the script can't: faces covered, dogs cut or blurred, colour pairs, halos, seams at clip edges, empty
   bands, balance against the references.
4. Only then commit, push and confirm the live URL answers 200. Tell the owner what changed, where, and what was
   not verified.

## Checklist of the corrections the owner had to repeat (check each one, every time)
- [ ] Title glued under the lockup with the same small gap everywhere; title big, lockup small.
- [ ] No title over a face; no fade over a head (use `fade=0` or a smaller clip when a head reaches the clip's top).
- [ ] Dog not cut at the bottom with empty space above: shrink the clip (`width=`) or lower it, then re-check.
- [ ] Condensed lines never touch each other; rounded lines tight.
- [ ] Badge at the right, stepping a little onto the title; never over a face, never stranded at the bottom.
- [ ] Words inside blocks or circles keep their margins; nothing kisses an edge.
- [ ] No letter or digit cut by a mask, a clip-path or an edge, after the animation ends: `tools/clip-check.js` returns `[]` at desktop and 375 px.
- [ ] Clip blocks keep the clip's shape (dog whole); two blocks, not three, unless the design asks for it.
- [ ] Product visible in every dog image: collar / leash / harness inside the frame and above the fold, nothing on top of it.
- [ ] No pure white: titles and buttons in cream `#FBEAD0`, never `#fff`.
- [ ] Colour pairs: pastel/"crazy" pairs that suit the clip's wall; no navy + mustard, no Boca blue + yellow.
- [ ] No code-drawn mockups or AI mockups with a loose lockup; photographic mockups only.
- [ ] Every new thing also on the home, in two columns, four per block.
- [ ] Webs are e-commerce, not a brand manual: no section titles or notes that explain the design ("Los afiches", "el texto va…"); campaign mechanics become product blocks that link to the shop.
- [ ] Menus shrink on scroll into a centred, rounded, floating pill; FAQ centred; best sellers centred between the title and "Ver toda la tienda".
- [ ] Scrolling strips (announcement bar, tickers, word streams) never leave empty space: text repeats to cover any width, also before fonts load (`web/shop.js`, `web/strips.js`). Check at 2400 px wide.
- [ ] Wait for the GitHub Pages deploy to finish before saying something is live; check the phone (390 px) top to bottom without asking.

## 10. Brand case pages (owner, 2026-12-05 → 12-07, Cositas Lindas Co. case)
- Screens of our own sites shown in a grid: shoot them clean. Hide pop-ups, roulette/welcome modals, purchase toasts, WhatsApp
  and floating buttons, and the Brand Machine tab; stop sliders (reduced motion) so no hero is caught mid-slide; each cell
  shows a whole first screen (same aspect as the shot, nothing cropped half-way). Script: `shoot3.cjs` pattern in the case notes.
- Show ALL the good landings, with the big-photo headers first; the owner's favourites lead (photo + card heroes).
- The 80s campaign photos go big: one header per photo, in browser frames and on device photo mockups, and in horizontal
  street pieces (subway panel, wall, hoarding, shop sign) — not only vertical posters. Branding mockups sit high on the page.
- Motion is shown, not described: the site intro (letters drop, colour bars lift) as a looping plate, and a board of small
  square tiles with each animated piece (bars, rings, flower, falling letters, word strip, countdown, toast, stock bar).
- Ring/circle animations expand outward from the centre and keep growing (new rings are born in the middle); never a
  shrink-and-grow pulse.
- Mails and newsletters get their own plate with every mail, plus phone mockups.
- A floating card never sits glued to the edge and never covers the subject or the logo in the photo.
- Fanned cards: on hover the card comes out and moves to the front.
- A screenshot on a section of its own colour needs contrast: soften the section colour (e.g. light mustard behind a page
  that has mustard blocks).
- The Brand Machine menu starts collapsed on case pages (`data-min="1"` on the nav.js script).
- A big change = a new version (caso-v002); the earlier one stays, frozen with its own CSS copy.
- Stacked/fanned cards (posts fan): the box is sized from the cards (card width × steps), so the last card is whole with
  air under it at every width; never a fixed height that crops the last photo. The cards deal in one by one when the
  block enters the screen (owner, 2026-12-07).
- A brand case has ONE stable link to show (`presentacion-de-marca.html`, "Presentación de marca" in the hub); numbered
  rounds (`caso-v001`, `caso-v002`) are frozen copies with their own CSS, listed below it as archive (owner, 2026-12-07).
- Text inside a circle (rings plate) keeps clear margin to the circle's edge: the logo is about 3/4 of the circle's width.
- Owner's round of 2026-12-07 on the presentation page (each one is checked by a tool now):
  - No stray pixels: screenshots and crops never carry a 1–6 px line of another colour on a side (a border, the next
    block caught in the shot). `caso.py web()` trims them from screenshots; `python3 tools/edge-check.py <page>` lists
    what is left (photos that just run to the edge can show up there: look before cutting).
  - Content inside a rounded tile (motion squares, counters, cards) keeps air to the edges; a framed plate (browser
    frame, intro animation) never has the colour of the block behind it, so its edge reads; text in a circle keeps clear
    margin. `tools/case-check.js` (pad / melt / circle) in the page at 1500, 390 and 375: 0 issues.
  - A header photo under a text card: the card never covers the product, a face or words printed in the photo (a logo
    in chrome, a sign). Pick a photo whose free side sits under the card; never a photo already used on the page.
  - Cover titles (the brand-manual cover) are big: about twice the size of a normal slide title.
  - Stickers/badges ("nuevo nuevito") take the brand symbol's shape (the flower) in a brand colour, not a plain black circle.
  - A photo inside a card is not too vertical: square or landscape unless the card is a story.
