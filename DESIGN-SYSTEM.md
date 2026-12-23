# MarlonWalksLA design system: "Sunlit colors of Ernesto" (locked Dec 12, 2026)

Every page follows the same 3 layers. Layer 1 never changes. Layer 2 gives each page its signature color. Layer 3 says where the other colors go. References: Home (`page-embeds/home-sunlit.css`) and the Agency pages (`page-embeds/agency-page.css`). If a rule here and old code disagree, this file wins; list the disagreement under "Known deviations" at the bottom.

## Layer 1: fixed shell (identical on every page)
- **Canvas:** Warm Linen `#F6EFE4`, broken up by 1 or 2 open sections sitting directly on the linen.
- **Bookends (top and bottom):** Warm Cream `#FFFDF8` topped with the petite repeating `papel-picado-110.webp` (about 50px tall).
- **Inner cards:** Crisp White `#FFFFFF`, 14px radius, soft diffused shadow, equal heights, action buttons on the same baseline. Exception: cards in a 3-up parallel row use the colored outline and 20px radius from Layer 3.
- **Washi tape:** always one soft warm California yellow, `#F5D478` / `rgba(244, 206, 100, 0.78)`. No other tape color.
- **Fonts:** `Lilita One` display (headlines), `Fredoka` UI (pills, labels), `Nunito` body, `Caveat` handwriting (photo captions, Marlon and Ernesto signatures). No fifth font.
- **Buttons:** California Gold `#F4C430` (hover `#E5B420`) with `#1D242B` ink for primary calls to action. WhatsApp Green `#157A3B` (hover `#116530`) with `#FFFFFF` ink, used only for WhatsApp.
- **Personal signature (Caveat):** dark Bougainvillea Pink ink, `#B84E68` (`--pen` in `home-sunlit.css`), for Marlon and Ernesto subheads and sign-offs. Use it on Cream or White only (4.77:1 on `#FFFDF8`, 4.85:1 on `#FFFFFF`). It is 29px bold handwriting, which counts as large text. On any pastel card use `#8E4157` (5.8:1 or better).

## Layer 2: page signature color (photo frames and key accents)
| Page | Frame | 4px bar | AA text | Soft fill |
|---|---|---|---|---|
| Home (hub) | pillar-matched on the 3 doors; Pink frame on the Marlon and Ernesto hero | n/a | n/a | California Gold `#FDEFC8` |
| Travel agencies | `#F8CE9A` | `#E07A5F` | `#9E442C` | `#FCEADE` / `#FCDCC4` |
| Private tours | `#B7DEC2` | `#5A9367` | `#2E6B3E` | `#DFF0E3` |
| Free tour (DTLA) | `#9ECDE6` | `#3A86A8` | `#2A6C8A` | `#DDF0F9` |
| Guides and About | `#F0B6C6` | `#D46A8C` | `#B43E63` | `#FBE8EC` |

**Photo frame rule**
- A photo on a White or Warm Cream card gets the page's signature frame with a `#1D242B` caption.
- Never color on color: a photo sitting directly on a colored pastel postcard gets a Warm Cream `#FFFDF8` frame with a soft paper shadow and yellow tape, so it lifts off the cardstock.
- Hero highlights: the 3-color pastel highlights belong to the Home hub only. Other pages stay clean or highlight one phrase in their signature color.

## Layer 3: where the other colors go
- **Middle postcards** rotate through Sky Blue `#DDF0F9`, Sunshine Gold `#FDEFC8`, Palm Green `#DFF0E3`, Sunset Peach `#FCEADE`, Soft Bougainvillea `#FBE8EC`. Never one color alone, never the same color back to back.
- **Parallel cards and steps (multi-card colored outlines, Dec 12):** 2 or 3 white cards side by side in a row get a **2px solid colored outline, 20px radius and the soft shadow `0 10px 28px rgba(84,62,40,.08)`**, exactly like the Home 3-door hub (`.hm-door` in `home-sunlit.css`). The outline color is the card's accent: the same color as its numbered circle or its tier pill, so the two always match. Round 5 (Dec 12) changed the agency "How we work" cards to a 4px top color bar plus a soft tinted border (see Warmth for text-heavy sections below); the tier cards keep the 2px outline. Set the color once as a CSS variable on the card (`--ac` on Home, `--c` on agency steps, `--acc` on agency tiers) and use it for the outline, the circle or pill, and the pill's tint.
  - Accent order for 3 cards: Terracotta Coral `#E07A5F`, Pacific Blue `#3A86A8`, then Palm Green `#5A9367` (steps, "How we work together") or Deep Marigold Gold `#D4A017` (tiers, "Group sizes and transport").
  - Pill tints stay soft: coral `#FCE3DA`, blue `#DDEFF7`, gold `#FCEFC6`, green `#DFF0E3`. Ink inside the card is always `#1D242B`.
  - Gold outlines use `#D4A017`, not the button gold `#F4C430` or its hover `#E5B420`: it stays crisp on white.
- **Cross-pillar buttons and exits:** a secondary exit pill takes the destination page's soft fill with `#1D242B` ink. Sky Blue = Free tour, Light Apricot `#FCDCC4` = Agencies, Soft Palm = Private, Soft Bougainvillea = Guides.
- **Ernesto corner stickers on photo frames:** an Ernesto cutout may overlap the bottom-right corner of a photo frame. Size and place it like Camera Ernesto on the Home hero: `right: -12px; bottom: -12px; width: 68px`; at 480px and below `62px` with `right: -10px; bottom: -14px`; at 380px and below `56px`. Phone captions get about 30px right padding so the sticker never covers them. The sticker is a `<button>` with an `aria-label`; the image has `alt=""`, explicit `width` and `height`, and is resized to about 3x its display width (204px wide for a 68px sticker). Tap or hover gives one short transform (hop: `translateY(-4px) rotate(2deg)`; camera: starburst flash plus `rotate(-8deg) scale(1.08)`), skipped for reduced motion, nothing runs while idle. Agency hero = Santa Monica Ernesto, Hollywood photo = Camera Ernesto. Exception (Dec 12 round 5): the agency hero sticker is sized by height (`height:116px; width:auto`, 86px at 640px and below) and runs the click-only sunset animation (see Warmth for text-heavy sections). Its phone caption padding is 56px with a 1.5rem caption so the line stays on one row.
- **Layered outline rule (Marlon, Dec 23):** crisp dark ink outlines (`#1D242B`; Ernesto's own lines `#27302E`) and saturated piñata shading are for Ernesto and drawn scenes only. UI cards, inputs and secondary containers stay borderless or softly shadowed; the 2px colored outline on parallel cards above still stands. Inline Ernestos are clean cutouts with no watermark or baked-in wordmark. Jersey, team logo or number art (Lakers #24, LA team cap) is flagged for IP/legal review and stays off commercial and guide pages.
- **Photo versus illustration (Marlon, Dec 23):** Marlon's real location photos go in stop cards and proof strips, with explicit `width` and `height`, `loading="lazy"` below the fold, and eager plus high priority only for a true hero image. One-off Ernestos per place are for flagship guides and moments. Secondary stops and food lists use a shared Ernesto or a category badge, so content is never blocked by art.
- **Place guides (Dec 23):** `page-embeds/place-guide.css`, `place-guide.js`, `place-scenes/<place>.js`, built by `tools/build_place_guides.py`. All words, for every tap point and time of day, are in the page HTML. The drawing has no words in it.
- **Guide category tags:** Blue = Start Here (landmarks, transit). Orange = Food. Green = Outdoors and neighborhoods. Pink = Local picks and photo spots.

## Site-wide rules
- **Photo brightness:** `filter: brightness(1.1) contrast(0.95);` only on shadowed or night photos (Home hero, agency Hollywood and Santa Monica Pier). Leave bright daytime and sunset photos alone (agency Venice hero). A photo that needs more lift overrides it per figure with `--lift` (agency Santa Monica Pier: `brightness(1.22) contrast(.94)`, so faces match the Hollywood photo).
- **Accessibility:** aim for Lighthouse 100. `#1D242B` ink on every light pastel. Darkened accent inks: `#2A6C8A` blue, `#B43E63` pink, `#9E442C` orange, `#2E6B3E` green. `#157A3B` on WhatsApp buttons.
- **Editorial:** no em dashes. Never the word "Polaroid" (say "photo" or "instant photo"). No "on foot" or "a pie" next to "walking tour" or "Free Tour". FAQ "Good to know" / "Bueno saberlo" opens one item at a time, #1 open on load. Ernesto Easter eggs cost nothing while idle and stay on the page. No corner postage stamps on section cards. Also: simple words, "Explore" as the key verb, "Latin America" in full, no emoji.
- **Speed and AI crawlability:** aim for 95+ mobile Performance. All core copy and FAQs sit in the server-rendered Webflow HTML (no JS-fetched `.html` drafts). Use `papel-picado-110.webp`. Card photos 640 to 800px wide as WebP or AVIF with explicit `width` and `height`. Hero LCP image `loading="eager" fetchpriority="high"`. No duplicate font loads.
- **Publishing:** test site first. Live only after Marlon types the go-live phrase.
- **Arrows (Marlon, Dec 14):** an arrow means "this takes you to another page". Links and link cards that leave the page carry an arrow (circle arrows on cards, arrows inside "Explore all" pills). Anything that stays on the page has no arrow: jump links, filters, Near me, toggles, form buttons. This replaces the older "solid pills = no arrows" reading of the agency jump pills.
- **Card styles:** info cards use the 2px outline in their color (Layer 3 default). Link cards that go to another page (guide sign-off offers) use a 4px top bar in their color, with the arrow circle in the same color as the matching "Explore all" pill.
- **Guide map pins (Marlon, Dec 14):** to explore = the guide's color with a white icon for the kind of place (Start here blue `#3A86A8`, Food orange `#CF6A47`, Areas and coast light green `#5A9367`, Local picks pink `#D46A8C`); saved = yellow `#FFD43B` with a dark icon; been there = dark green `#2E6B3E` with a white check instead of the place icon (also when saved). On green guides this reads light green to dark green. Pink stays for Marlon and Ernesto, not the maps.
- **Guide categories (Dec 14):** LA Essentials / Lo esencial de LA = blue (LA Tourist, Free Tour, Downtown LA, Free LA, Hollywood); Food / Comida = orange (Alex, Tacos); Beaches and parks / Playas y parques = green, nature only (Beaches and Coast); Marlon's picks / Favoritos de Marlon = pink (Film and TV, Photo Spots, Latino LA, Music). CMS option slugs stay start-here, food, areas-coast, local-picks.
- **Guide sign-off cards:** every guide card is pink, next to the yellow tour cards (Ernesto's colors).

## New page checklist
1. Pick the page's signature color (Layer 2) and write it at the top of the page's CSS.
2. Build the Layer 1 shell: linen canvas, cream bookends with the banner, white 14px cards.
3. Rotate the middle postcards (Layer 3). Add one open section on the linen.
4. Frames and captions per the photo frame rule. One tape color.
5. Run accessibility (target 100), mobile speed (target 95+), a phone-width check (360, 390, 430), and a line-by-line diff of Webflow against the repo.

## Known deviations (found Dec 12, 2026, not yet resolved)
1. **WhatsApp green.** `home-sunlit.css` still has `--wa: #1C9B4B` (hover `#16823E`), and `claude/CANON.md` and `claude/gemini-design-brief.md` still say `#1C9B4B`. Standard is `#157A3B` (hover `#116530`).
2. **Pink hex values disagree.** Home uses `--pen #B84E68` and `--pink #8E4157`. The Layer 2 table says AA text `#B43E63` and bar `#D46A8C`. `#B84E68` is only 4.1:1 on `#FBE8EC`, so it must stay on cream or white.
3. **Bars versus outlines. Resolved for parallel white cards (Dec 12):** the 2px colored outline is now the standard (Layer 3) and the agency steps and tier cards use it. Still open: the Layer 2 table has a "4px bar" column; treat it as the page's accent color for outlines, number circles and pills.
4. **Pillar colors changed.** `claude/CANON.md` (Dec 10) and the design brief say Free = pink, Private = orange, Group = green. Now: Agencies orange, Private green, Free blue, Guides pink.
5. **Buttons font.** Layer 1 says Fredoka for buttons. All gold and WhatsApp buttons on Home and Agency use Lilita One (older rule: Lilita One for headlines and buttons).
6. **Banner height.** Agency banner is drawn at 60px (52px on phones); the standard says about 50px.
7. **Radius.** Agency outer postcards are 20px. Inner white cards are 14px, except 3-up parallel cards (agency steps and tiers, Home doors) which are 20px. The Layer 1 line now names the exception; the agency case-study and guest-quote cards are still 14px with no outline.
8. **Legacy styles.** `site.css`, `global-vars.css`, `guides-page.css`, the Webflow Brand (Postcard) variables (`brand-variables.md`: ink `#27302E`, button yellow `#FFD43B`, hard offset shadows) and the older Home draft files still use airmail edges, black outlines or the old palette.
9. **Agency page `.ag-done`** has no Marlon and Ernesto handwritten sign-off, so there is nothing to recolor.
10. **`.is-gold` class on Home is green.** `.hm-door.is-gold` in `home-sunlit.css` sets Palm Green `#5A9367`, and the blue door is `.is-pacific`. The class name says gold but the color is green. Rename it, or keep it and do not read it as the gold accent.
11. **Three golds.** Button gold `#F4C430` (hover `#E5B420`), soft fill `#FDEFC8` / `#FCEFC6`, and now the outline gold `#D4A017`. The agency tier pill tint is `#FCEFC6` while the Home soft fill is `#FDEFC8` (a 1-step difference). The Dec 12 request listed `#DFF0E3` next to the gold outline, which is the Palm Green soft fill, so the Large pill kept its gold tint `#FCEFC6`.
12. **Gold outline contrast.** `#D4A017` on white is about 2.4:1. It is a decorative card outline (all text inside is `#1D242B`), so it does not fail text contrast, but it is lighter than the coral and blue outlines. Do not use it for essential controls.
13. **Other card rows still on the old look.** The agency case-study cards (2-up) and guest quote cards (3-up) have no colored outline yet. The guest quotes are the only other 3-up row on the agency pages; decide whether they should follow the rule or stay quiet reviews.
14. **Explorer sticker swap.** The agency hero used Hiking Ernesto (`6ae4300bb3475c17e0bb3730_Hiking.avif`, 208x400, shared with the Home guides) until Dec 12. It is now Santa Monica Ernesto, resized from the Library file `6ae4300b9212a0209aa9528b_Santa Monica.avif` (319x400, 18 KB) to `6b1cbb3302632ba37dcc29b2_ernesto-santa-monica-204.avif` (204x256, 9 KB). The class name `.ag-explorer` is kept for the hop behavior.
15. **Round 5 wording clash.** The spec asked for a "Most popular for agencies" badge. That is an unverified claim, so the Large tier shows "Best for agency groups" / "Ideal para grupos de agencia". Swap only if it is true.
16. **Two card styles in one section family.** "How we work" cards use a 4px top bar plus a soft tinted border; the tier cards use the 2px outline plus a tinted header band. Both follow the card's accent color. Layer 3 still describes the 2px outline as the default.
17. **Spec titles kept short.** The round 5 spec's ES titles differed from the live ones, so the existing ES titles stay and only the Caveat subheads are new.
18. **Caveat ink.** The round 5 subheads use `#9E3054` (7:1 on white, 5.9:1 or better on the pastel cards), not `--pen #B84E68` or `#8E4157`.
19. **Arrows dropped from tier pills.** All three jump pills (Small, Medium, Large) have no arrow now, not just the gold one.
20. **Overflow clip.** `.ag { overflow-x: clip; }` was added because the sunburst layer pushed the page 1 to 3px wide on phones.
21. **Stamps came and went.** `agency-page.css` carried a Dec 10 note "stamps removed site-wide (stickers instead)". Round 5 re-added three corner stamps on Dec 12 against that note; they are now removed again, with the CSS (`.ag-stamp`) and the builder code deleted. Follow the Dec 10 note and this file.
22. **Legacy Home hero still draws ink stamps.** `page-embeds/home-hero.css` (`.mwh-stamps svg.stamp`, set in the corners and bottom of the old Home hero) and `page-embeds/MAP.md` (lists Home as `home-hero`) predate the Sunlit Home. `home-sunlit.css` has no stamps. If the old hero is still loaded anywhere, it breaks the no-corner-stamps rule; confirm and retire it.
23. **Ink stamps elsewhere are a different feature.** `stamp-lib.js`, `passport.js`, `stamps-index.js`, `story-stamp.js`, `stamp-page.js` and `page-embeds/stamps.py` draw passport and photo-card ink stamps. They are collectibles, not decoration, and are not covered by the no-corner-stamps rule.
24. **Layer 3 outline rule still wins by default.** The agency "How we work" cards use a 4px top bar plus a soft border, and the tiers use a 2px outline plus a tinted band. New 3-up cards elsewhere should start from the 2px outline and only use the top bar for numbered steps.

## Warmth for text-heavy sections (agency pages, final Dec 12)
The rule: text-heavy middle sections get warmth from type, color and small icons, never from corner postage stamps or heavy images. Home and Agency share this language.
- **No corner postage stamps.** Do not put SVG postage stamps or cancellation marks in the corner of section cards on any page. (Round 5 tried three on the agency pages and removed them the same day.) Ink stamps inside the passport, the Home photo cards and the guide stamps are different things and stay.
- **Hand subheads (`Caveat`):** a Caveat line in `#9E3054` under the Lilita title of each middle section (How we work, Group sizes, Tell me about your group). Gray intros stay to one short line so they do not collide. Older pen colors `#B84E68` and `#8E4157` stay on other pages.
- **Top accent bars and color-matched circular icon badges (How we work):** white, 20px radius, 4px top bar in the card color, softer border `rgba(color,.25)`, 28px tinted circle icon badges, and a dashed route line between cards above 860px. Colors: Coral `#E07A5F`, Pacific Blue `#3A86A8`, Palm Green `#5A9367`.
- **Tinted tier header bands and soft CTA pills (Group sizes):** tinted header bands (Small `#FCEADE`, Medium `#DDF0F9`, Large `#FDEFC8`) with matching icon ink. Jump links are full-width soft pills with no arrows. The Large card carries a badge reading "Best for agency groups" / "Ideal para grupos de agencia". Only claim "Most popular" if it is true.
- **Quote form card:** white, 4px `#E07A5F` top bar, richer paper shadow, Tour Guide Ernesto 54px riding a faint dashed trail behind the five progress dots.
- **Height-sized hero sticker:** Santa Monica Ernesto is sized by height (116px desktop, 86px at 640px and below), tucked bottom-right of the hero frame. Hover tilts, click or tap runs ocean sway, sunburst glow and four sparkles, and the Venice photo warms for about 1 second. No idle animation. The spec CSS is scoped as `.ag-pol .ag-sunset-img` to beat `.ag-pol img`.
- **Overflow:** `.ag { overflow-x: clip; }` keeps the burst layer from adding sideways scroll on phones.
