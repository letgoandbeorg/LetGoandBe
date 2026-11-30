# Let Go & Be — founding edition 0.2.1

More Life. Less Noise. A sanctuary in an increasingly noisy world. Powered by MONK . AI.

## Start here: the only package you need

This replaces v0.1. Do not mix files from the two ZIPs. The existing GitHub repository is the single source of truth. No local coding tools needed.

1. Extract the ZIP. Open the `letgoandbe` folder, then `public/index.html` in your browser. Try the home cards, One Minute Here (guided, silent, or personalised), wisdom search, evening mode and written guidance. Local audio depends on your browser. Offline installation needs the hosted HTTPS website.
2. Open your existing private GitHub repository `letgoandbe`. If v0.1 is already staged, commit it first as `Founding edition v0.1`. Then use Add file > Upload files in the same repository. Existing files with the same paths will be updated; new files will be added. Review the changed files before committing. In Finder open the inner `letgoandbe` folder, select its contents, and drag them into the GitHub upload area. Do not upload the ZIP or the enclosing folder. Check that `public/`, `src/`, `docs/`, `tests/`, `package.json`, `wrangler.jsonc` and `README.md` appear at repository root. `.gitignore` is optional for this browser upload; Finder hides it by default. Commit with message `v0.2.1 - Enhanced sanctuary and Returning Light identity`. Never upload credentials.
3. At dash.cloudflare.com choose Workers & Pages > Create application > Import/Connect Git repository (wording varies). Select GitHub, authorise only this repository, choose `letgoandbe` and branch `main`. Choose a **Worker**, not Pages. Worker name `letgoandbe`; root directory repository root (blank or `/`); build command `npm test`; deploy command `npx wrangler deploy`. Workers Builds installs dependencies automatically; if not, build command `npm install && npm test`. No output directory is required for Workers; assets are configured in Wrangler. Keep Workers Free. Deploy, open the temporary workers.dev URL. It should show the sanctuary and written guidance, NOT live AI. Visit `/api/status` on that same origin; expected `{"enabled":false,"sitekey":null}`.
4. Test the site on your Mac and phone. If satisfied, Worker > Settings > Domains & Routes > Add > Custom Domain > `letgoandbe.org`. The domain must be active in Cloudflare. Don't delete email or other unrelated DNS records. Verify HTTPS and test again. Optionally add `www.letgoandbe.org` as a second custom domain. Do not promote the AI as live yet.
5. Next, follow `docs/AI-AND-SAFETY.md` to test live MONK.AI in an Access-protected staging Worker before enabling it on the public site. No website code edits: `AI_ENABLED`, `TURNSTILE_SITEKEY` and `TURNSTILE_SECRET` are dashboard secrets, absent by default. Production and staging are separate. Do not enable before configuring and validating access protection. Stay on Free; daily quota is variable. Public AI is not certified safe by automated tests.

## What's included

- `public/`: responsive app-like hub, guided minute scripts, optional local device voice and synthesized chime, 50 wisdom entries, 30 daily reflections, printable companion, day/evening appearance, share control, manifest and offline service worker. No accounts or analytics. Install support varies by browser; on iPhone use Safari Share > Add to Home Screen. Offline files require a successful initial online visit; AI needs internet. No conversation caching.
- `src/`: Worker and portable MONK.AI prompt. Model chosen by `AI_MODEL`. The existing ChatGPT plugin is not embedded.
- `docs/`: charter, continuity, AI pilot and testing.
- `tests/`: mocked server tests and content tests. Optional local developer commands `npm install`, `npm test`, `npm run dev`.

Deployment and future updates: commit whole changed files to the existing repository, never splice code fragments. GitHub records each version; Cloudflare can deploy pushes. Keep a ZIP backup. When changing offline assets increment the cache name in `public/sw.js`. Check both fresh and already-installed clients.

Official docs: https://developers.cloudflare.com/workers/ci-cd/builds/ ; https://developers.cloudflare.com/workers/configuration/routing/custom-domains/ ; https://developers.cloudflare.com/workers/wrangler/environments/ ; https://developers.cloudflare.com/workers/configuration/cloudflare-access/ ; https://developers.cloudflare.com/workers-ai/platform/pricing/

Brand mark: Returning Light, the original generated open brushstroke artwork, cropped and resized for the website, favicon and app icons. The earlier simplified mark.svg is retained for compatibility, not used as the primary logo. No legal clearance or guarantee of uniqueness; review similar marks before wider commercial use.
