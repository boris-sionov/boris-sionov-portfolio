# Boris Sionov Portfolio — Repository Guide

## Project

Boris Sionov's personal portfolio for senior QA and automation roles. It is a static site with no framework, package manager, build step, test runner, or linter.

Run it locally with:

```bash
python3 -m http.server 4001
```

Open `http://localhost:4001`.

## Source files

- `index.html` contains the single-page portfolio.
- `css/style.css` is the active stylesheet and includes responsive and theme rules.
- `js/script.js` contains all interactions.
- `projects/*.html` are standalone case-study pages.
- `img/projects/illustrations/` contains the current project artwork and saved generation prompts.
- `PRODUCT.md` and `DESIGN.md` are the local product and visual source of truth. Read them before changing content or visual direction.

Only Unicons, Google Fonts, and the GoatCounter visit counter (`index.html` only, account `borissionov`) are loaded externally. Legacy CSS and JavaScript libraries in the repository are not part of the active site.

## Current implementation

### Site structure and interactions

- The rendered section order is Home, About, Portfolio, Skills, Experience, and Contact.
- `script.js` moves Portfolio after About at runtime and keeps the matching navigation order in sync.
- The hero role uses a custom dependency-free typewriter.
- The project area is a seven-slide carousel with arrows, dots, autoplay, hover/focus pause, and reduced-motion handling.
- Experience and education cards expand with click, Enter, or Space.
- Dark mode is the default. The theme toggle stores the choice in `localStorage['theme']`.
- Light/dark project art is switched with `.project__art--dark` and `.project__art--light`.

### Completed visual and content work

- The hero uses the optimized `img/boris-sionov.webp` portrait.
- The About section has four stats:
  - `9 Years in QA`
  - `5 Years in System Integration`
  - `7 Platforms Tested`
  - `QA Manager / IDF Reserve`
- Mobile Experience and Education timeline entries use icon badges.
- Desktop project cards use a uniform 480px carousel height and show Overview, tags, and an optional CTA.
- Mobile project cards are ordered as text, image, tags, and CTA, with corrected dividers and spacing.
- Active images use WebP, explicit dimensions, and lazy loading where appropriate.
- Every portfolio project has matching dark and light artwork.

### Portfolio projects

The runtime order is intentional:

1. Mobile Automation Project
2. TV Bench
3. Smart TV QA Management Tool
4. QA Dashboard
5. Cross-Platform Smart TV Framework
6. QA Agents
7. Web Automation

Current visual/content decisions:

- TV Bench uses its video thumbnail (`img/projects/tv-bench/thumbnail.webp`) as artwork in both themes until dark and light illustrations are made. The card artwork links to the YouTube video; the case-study page embeds it.
- Mobile Automation shows overlapping iOS and Android phones, mobile gestures, and several code snippets.
- QA Dashboard uses a purpose-built release and platform visibility illustration.
- QA Agents describes two specialized agents: a Jira-ready issue generator and a platform-aware Testomat.io test-suite agent.
- The project titles are `QA Agents` and `Web Automation`; do not add the employer name to these project names or their artwork.
- `FreeTV` remains in Work Experience because it is the employer name.
- The route `projects/freetv-qa-tool.html` is retained to avoid breaking the existing case-study link; its visible project name is `Smart TV QA Management Tool`.

## Editing rules

- Preserve factual content and direct contact links. Do not invent screenshots, metrics, testimonials, integrations, or confidential artifacts.
- Keep the site dependency-free unless a real requirement justifies a dependency.
- `style.css` is intentionally one stylesheet. Edit the relevant section in place rather than splitting it into component files.
- Do not reconnect the unused AOS, Typewriter.js, jQuery, Bootstrap, or Argon files. Existing `data-aos` attributes are inert legacy markup.
- Bump the `?v=YYYYMMDDx` query string in every affected HTML file after editing `style.css` or `script.js`.
- Preserve keyboard access, visible focus, contrast, reduced-motion support, semantic HTML, and responsive readability.
- Keep image `alt`, `width`, `height`, and `loading` attributes accurate.

## Verification

There are no automated tests. After a change:

1. Serve the repository on port 4001.
2. Check desktop and mobile layouts.
3. Check dark and light themes.
4. Exercise carousel controls, navigation, timeline expansion, and project links when relevant.
5. Confirm the browser is loading the latest cache-busted CSS and JavaScript.

## Local-only material

- `.impeccable/` stores design-tool state and is not served.
- `.history/` contains editor backups and is not a source of truth.
- Facts about experience come from Boris. Old CV files hold outdated claims; do not copy from them.
