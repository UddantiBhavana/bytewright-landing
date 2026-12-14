# Bytewright – responsive landing page for a college technical club

Static, mobile-first landing page built with HTML and Tailwind CSS v4 (local CLI build, no CDN). It has a Flexbox navigation bar, a Grid of event cards, a static membership form mockup and contact information.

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

To view the page locally, run the command below and open http://localhost:3000 (press Ctrl+C to stop the server):

```bash
npx serve dist
```

You can also double-click `dist/index.html`. If you use a different local server such as VS Code Live Server, serve the `dist` folder, not the project root.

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
- `scripts/shots.py` – script that produced the screenshots and the automated checks in "Test results"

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
| Check | Result |
|---|---|
| Local server | Ran `npx serve dist` and opened http://localhost:3000. Navigation, hero, three event cards, membership form with the "Mockup only" notice, and footer all displayed correctly. |
| Responsive layout (device toolbar) | At 320px the page is a single column with no sideways scrolling. At 768px and 1280px the hero, form and footer are two columns; the event cards are two columns at 768px and three at 1280px. |
| Keyboard focus | Pressing Tab moves through the skip link, logo, nav links, "Join the club", Full name, College email, "Request membership" and the email link in a logical order. Every control shows a visible focus outline. |
| Accessibility panel | The full-page accessibility tree shows banner, navigation "Main", main, labelled regions and contentinfo. The inputs are named "Full name" and "College email". Headings go h1, h2, h3 with no skipped levels. |
| 200% browser zoom | Text stays readable, the layout reflows, and there is no horizontal scroll bar. |
| Reduced motion | With `prefers-reduced-motion: reduce` emulated in the Rendering tab, the blinking caret in the hero stops. |
| Form submit / Network tab | Submitting an empty form shows "Please fill in your name and a valid email address." Submitting valid values shows "Mockup only: nothing was saved." The Network tab shows no request, confirming nothing is stored. |

### Issues found and fixed
In a 160px stress test (about 200% zoom of a 320px screen), the event cards and the submit button caused horizontal overflow. Adding `grid-cols-1` with word-breaking, and making the button full width on mobile, fixed both. A first attempt at `npm serve dist` failed because the correct command is `npx serve dist`.