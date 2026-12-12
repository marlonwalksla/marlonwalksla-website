# MarlonWalksLA design system: "Sunlit colors of Ernesto" (locked Dec 12, 2026)

Every page follows the same 3 layers. Layer 1 never changes. Layer 2 gives each page its signature color. Layer 3 says where the other colors go. References: Home (`page-embeds/home-sunlit.css`) and the Agency pages (`page-embeds/agency-page.css`). If a rule here and old code disagree, this file wins; list the disagreement under "Known deviations" at the bottom.

## Layer 1: fixed shell (identical on every page)
- **Canvas:** Warm Linen `#F6EFE4`, broken up by 1 or 2 open sections sitting directly on the linen.
- **Bookends (top and bottom):** Warm Cream `#FFFDF8` topped with the petite repeating `papel-picado-110.webp` (about 50px tall).
- **Inner cards:** Crisp White `#FFFFFF`, 14px radius, soft diffused shadow, equal heights, action buttons on the same baseline.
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
- **Parallel cards and steps:** 2 or 3 side-by-side white cards are told apart with 4px colored top or left bars and tinted badges or step circles.
- **Cross-pillar buttons and exits:** a secondary exit pill takes the destination page's soft fill with `#1D242B` ink. Sky Blue = Free tour, Light Apricot `#FCDCC4` = Agencies, Soft Palm = Private, Soft Bougainvillea = Guides.
- **Guide category tags:** Blue = Start Here (landmarks, transit). Orange = Food. Green = Outdoors and neighborhoods. Pink = Local picks and photo spots.

## Site-wide rules
- **Photo brightness:** `filter: brightness(1.1) contrast(0.95);` only on shadowed or night photos (Home hero, agency Hollywood and Santa Monica Pier). Leave bright daytime and sunset photos alone (agency Venice hero).
- **Accessibility:** aim for Lighthouse 100. `#1D242B` ink on every light pastel. Darkened accent inks: `#2A6C8A` blue, `#B43E63` pink, `#9E442C` orange, `#2E6B3E` green. `#157A3B` on WhatsApp buttons.
- **Editorial:** no em dashes. Never the word "Polaroid" (say "photo" or "instant photo"). No "on foot" or "a pie" next to "walking tour" or "Free Tour". FAQ "Good to know" / "Bueno saberlo" opens one item at a time, #1 open on load. Ernesto Easter eggs cost nothing while idle and stay on the page. Also: simple words, "Explore" as the key verb, "Latin America" in full, no emoji.
- **Speed and AI crawlability:** aim for 95+ mobile Performance. All core copy and FAQs sit in the server-rendered Webflow HTML (no JS-fetched `.html` drafts). Use `papel-picado-110.webp`. Card photos 640 to 800px wide as WebP or AVIF with explicit `width` and `height`. Hero LCP image `loading="eager" fetchpriority="high"`. No duplicate font loads.
- **Publishing:** test site first. Live only after Marlon types the go-live phrase.

## New page checklist
1. Pick the page's signature color (Layer 2) and write it at the top of the page's CSS.
2. Build the Layer 1 shell: linen canvas, cream bookends with the banner, white 14px cards.
3. Rotate the middle postcards (Layer 3). Add one open section on the linen.
4. Frames and captions per the photo frame rule. One tape color.
5. Run accessibility (target 100), mobile speed (target 95+), a phone-width check (360, 390, 430), and a line-by-line diff of Webflow against the repo.

## Known deviations (found Dec 12, 2026, not yet resolved)
1. **WhatsApp green.** `home-sunlit.css` still has `--wa: #1C9B4B` (hover `#16823E`), and `claude/CANON.md` and `claude/gemini-design-brief.md` still say `#1C9B4B`. Standard is `#157A3B` (hover `#116530`).
2. **Pink hex values disagree.** Home uses `--pen #B84E68` and `--pink #8E4157`. The Layer 2 table says AA text `#B43E63` and bar `#D46A8C`. `#B84E68` is only 4.1:1 on `#FBE8EC`, so it must stay on cream or white.
3. **Bars versus outlines.** Home round 15 replaced bars with a thin 2px service-color outline on hub and guide cards. Layer 2 and Layer 3 ask for 4px bars. Needs a call.
4. **Pillar colors changed.** `claude/CANON.md` (Dec 10) and the design brief say Free = pink, Private = orange, Group = green. Now: Agencies orange, Private green, Free blue, Guides pink.
5. **Buttons font.** Layer 1 says Fredoka for buttons. All gold and WhatsApp buttons on Home and Agency use Lilita One (older rule: Lilita One for headlines and buttons).
6. **Banner height.** Agency banner is drawn at 60px (52px on phones); the standard says about 50px.
7. **Radius.** Agency outer postcards are 20px and inner cards 14px. The standard names only 14px.
8. **Legacy styles.** `site.css`, `global-vars.css`, `guides-page.css`, the Webflow Brand (Postcard) variables (`brand-variables.md`: ink `#27302E`, button yellow `#FFD43B`, hard offset shadows) and the older Home draft files still use airmail edges, black outlines or the old palette.
9. **Agency page `.ag-done`** has no Marlon and Ernesto handwritten sign-off, so there is nothing to recolor.
