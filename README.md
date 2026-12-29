# Ilyas Hadoiti — Portfolio 2027

An independently authored, client-side React portfolio preview for Ilyas Hadoiti. It includes six interactive conceptual business websites and a separate link to the actual URRIGHTCHOICE project. None of the fictional businesses is a client or a live merchant. The preview is not yet deployed.

## Run locally

Node.js 22+ and npm required.
```sh
npm ci
npm run dev
```
Open the URL printed by Vite. For a static production build:
```sh
npm run build
npm run preview
```
The production website is in `dist/`, using relative asset paths and hash-based navigation so it works on a GitHub Pages project subdirectory. No external API, account, key, paid service or login needed.

## Interactive concepts

| Concept | Functionality |
|---|---|
| Maison Safran / hospitality | Category menu filters, dietary text, order basket quantities and subtotal; local request preview |
| Atelier 27 / commerce | Search, category filters, product quantities, local checkout preview |
| Riad & Residence / real estate | City, property type, max budget, inquiry preview; fictional listings |
| Studio Nacre / appointments | Select service, date and example time, local appointment preview |
| Stockroom / operations | Filter / search stock, add or subtract units, recalculate KPIs, local draft invoice and adjustment log |
| Form & Field / creative | Category gallery filter, editable service brief, local form preview |

All state is local to the current React view and is reset when changing the demo or reloading. No real submissions, payment, appointments, invoice issuance, authentication, tax computation, database or stock transactions. Products, property listings, prices and brands are fictional examples. Visuals are locally authored SVGs and CSS rather than fetched or licensed stock photography. Contact links only open the user's own email composer; they do not send automatically.

## Technical scope

React 19, Vite 6, semantic HTML, CSS, JavaScript, reusable components and state-driven controls. The skills section represents Ilyas's existing learning/work experience. Laravel/PHP/SQL are shown as skill areas, not as implemented back-end components in these browser-only demos. In a production project, secure server-side validation, access control, order persistence, privacy, booking conflicts, payment providers and database migration would be designed separately.

English/French toggle on the portfolio landing page; the six demo interfaces are English. Each includes a visible "fictional brand / demo" banner and local-only labels.

## Test

```sh
npm run build
python -m pip install playwright
python -m playwright install chromium
python tests/smoke.py
```
The smoke script uses an available Chromium (or Playwright's installed Chromium) against a local HTTP server, checks every main interaction, verifies zero runtime JS errors, tests desktop and phone layouts, and writes screenshots into `tests/preview/`. No external traffic required during tests.

## Optional GitHub Pages publication

The owner must approve the exact preview before uploading to a **new** repository. Nothing here changes the user's existing private repositories, website or social profiles. Suggested new repository: `ilyas-portfolio-2027`. Initialize a new local git repository, review files and ensure no private material, authentication credentials or existing customer files are included. GitHub Pages can serve the static build using the included workflow; select **Settings → Pages → Build and deployment → GitHub Actions**. Deploy from the new repository after the owner confirms visibility. Do not pay for hosting.
