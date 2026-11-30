# Let Go & Be — founding edition 0.1

More Life. Less Noise. A sanctuary in an increasingly noisy world. Powered by MONK . AI.

## Start here (no software installation)

1. Unzip the project. Open `public/index.html` in your browser (double-click it on a Mac). Written guidance, timer, all 50 library entries and 30 daily reflections work locally. Live AI is intentionally OFF. The first edition is not a public deployment yet.
2. Review the site, including on a phone, and edit the content in `public/wisdom.js` if desired.
3. Create a **private** GitHub repository named `letgoandbe`. Upload the contents of this folder (not the outer ZIP). Keep the folder structure: `public`, `src`, `docs`, `tests`, and root configuration files. GitHub's web upload can accept files/folders via drag and drop; check that hidden `.gitignore` is included. Do not upload secrets.
4. In Cloudflare, open Workers & Pages, create a **Worker** using your GitHub repository, authorise access to this repository only, and choose `main`. Set Worker name to `letgoandbe` (same as `wrangler.jsonc`). Root directory is the repository root. No framework build is needed. Deploy command: `npx wrangler deploy`. Cloudflare handles the Node toolchain, so your Mac does not need to run Wrangler. If dependencies are not installed automatically, use `npm install` as the build command. Test the generated `workers.dev` URL. Dashboard wording can change.
5. Once the preview works, select the Worker > Settings > Domains & Routes > Add > Custom Domain. Enter `letgoandbe.org` (and optionally `www.letgoandbe.org`). The domain must be active in your Cloudflare account; inspect any existing DNS entries before changing them. Don't remove email-related records. Check HTTPS and test the public site on a second device.

Alternative static launch: use Cloudflare Pages direct upload of **only the public folder**. This is easiest for the zero-AI site, but does not deploy the Worker. If choosing this alternative, don't bind the domain to both projects. Move to the Worker later when ready for AI.

## Before enabling live MONK.AI

Read `docs/AI-AND-SAFETY.md`. The AI connection is prepared, not live-tested. Keep it disabled until the checklist is satisfied. The written search is clearly labelled, not a simulated AI. No payment system exists. Stay on Workers Free to prevent AI overages; limits and model availability can change. No guarantee of free capacity indefinitely.

## Files

- `public/`: site assets, hand-authored SVG mark, styles, JS, original wisdom content.
- `src/`: Worker and portable MONK.AI core prompt.
- `docs/`: ethical charter, continuity, AI pilot instructions and testing guidance.
- `tests/`: local Node tests with mocked Cloudflare bindings (no API calls).

## Local developer commands (optional)

On a supported current Node version: `npm install`, `npm test`, `npm run dev`, `npm run deploy`. Your older Mac need not run these; GitHub and Cloudflare can perform cloud builds. Run tests before changes; mock tests are not a substitute for actual browser, model and production testing.

Official documentation:
- https://developers.cloudflare.com/workers/ci-cd/builds/
- https://developers.cloudflare.com/workers/static-assets/
- https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- https://developers.cloudflare.com/workers-ai/platform/pricing/
