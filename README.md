# Bytewright – responsive landing page for a college technical club

Author: YOUR NAME · Course: YOUR COURSE · Date: DECEMBER 2026

Static, mobile-first landing page built with HTML and Tailwind CSS v4 (local CLI build, no CDN).

## Screenshots
| 320px (mobile) | 768px (tablet) | 1280px (desktop) |
|---|---|---|
| ![320px](screenshots/landing-320.png) | ![768px](screenshots/landing-768.png) | ![1280px](screenshots/landing-1280.png) |

## Build instructions
Requires Node.js 18+.

```bash
npm install          # installs tailwindcss + @tailwindcss/cli
npm run build        # writes dist/styles.css and copies src/index.html to dist/
```

To view the page, open `dist/index.html` in a browser (double-click it). If you use a local server such as VS Code Live Server, serve the `dist` folder, not the project root.

Optional commands:

```bash
npm run watch        # rebuild CSS on change (run npm run build to copy index.html)
npm run shots        # screenshots, overflow check, Tab-order walk, accessibility tree dump
                     # needs: pip install playwright && playwright install chromium
```

## Files
- `src/index.html` – page source; `src/input.css` – Tailwind entry, theme tokens, focus and reduced-motion rules
- `dist/` – built output (committed so the page can be opened without building)
- `screenshots/` – `landing-320.png`, `landing-768.png`, `landing-1280.png`, `accessibility-tree.txt`
- `scripts/shots.py` – script that produced the screenshots and automated checks in "Test results"

## Layout choices
- **Documented breakpoint: `md` = 768px.** Below it everything is a single column. At 768px and up the hero, membership section and footer become two columns, and the event cards become a 2-column grid. At `lg` (1024px) the cards become 3 columns.
- **Flexbox** is used for the navigation bar (`flex flex-wrap justify-between`); links wrap instead of needing a hamburger menu, so no JavaScript is needed for navigation.
- **Grid** is used for event cards (`grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3`). `grid-cols-1` matters: it creates a `minmax(0,1fr)` track, so long words cannot push the page wider than the viewport.
- **Zoom:** all type and spacing use rem-based Tailwind utilities and text can wrap (`break-words`), so layout reflows at 200% zoom.
- **Semantics:** skip link, `header`, `nav` (labelled), `main`, labelled `section`s, `article` per event, `footer` with `address`. Headings: one `h1`, `h2` per section, `h3` per event card.
- **Form:** `Full name` and `College email` each have an explicit `<label for>`; focus shows a dark outline plus a yellow halo (`:focus-visible`).
- **Motion:** the only animation is the blinking caret in the hero code block, and it runs only under `prefers-reduced-motion: no-preference`.

## Form status (important)
The membership form is a **static mockup**. It has no `action`, and its small inline script only prevents submission and shows a message. **Registration is not persisted until a backend is added** (for example a POST endpoint that validates and stores name and email).

## Test results

### Automated (Chromium via Playwright, `scripts/shots.py`)
| Check | Result |
|---|---|
| Horizontal overflow at 320 / 768 / 1280px | none (`scrollWidth` equals viewport) |
| Stress test at 160px (≈ 200% zoom of 320) | none |
| Keyboard Tab order | Skip link → logo → Events → Join → Contact → Join the club → Name → Email → Submit → email link; all show a visible outline |
| Accessibility tree | see `screenshots/accessibility-tree.txt`: banner, navigation "Main", main, regions named by their headings, textboxes named "Full name" and "College email", contentinfo |

### Manual checks in my browser (DevTools)
- Keyboard focus: << what you saw, e.g. "Tab order matched; focus ring visible on every control" >>
- Accessibility panel: << e.g. "Name input is named 'Full name'; landmarks present" >>
- 200% browser zoom: << e.g. "no horizontal scroll, text readable" >>
- Reduced motion emulation: << e.g. "caret stopped blinking" >>
- Network tab on submit: << e.g. "no request sent, confirming nothing is stored" >>

### Issues found and fixed
At 160px the card grid and submit button overflowed. Adding `grid-cols-1` with word-breaking and a full-width mobile button fixed both.