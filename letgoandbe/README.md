# Let Go & Be — founding edition 0.5.6

More Life. Less Noise. A sanctuary in an increasingly noisy world. Powered by MONK . AI.

## Updating the already deployed site

1. Keep the currently deployed ZIP and its Git commit. Extract this ZIP into a separate local folder. For a local preview open `letgoandbe/public/index.html` in a browser (not a file preview app). Audio, offline installation and local storage may behave differently when opened as a file.
2. Open the EXISTING GitHub repository, main branch. **Click into the existing `letgoandbe` directory that Cloudflare uses as its build root**. The browser URL should end in `/tree/main/letgoandbe` if that is the exact directory name. Confirm you see `public`, `src`, `docs`, `tests`, `package.json`, `wrangler.jsonc` there. If the actual directory name differs, use the exact current directory. Do not upload at the repository root or make a new version folder. In that folder click Add file > Upload files. In Finder open the extracted inner `letgoandbe` folder and drag its **contents** into that upload page, not the enclosing folder or ZIP. Verify the paths shown before committing. No secrets in GitHub. Commit `v0.5.6 - Vocal AUM and missed chime guard` to main. GitHub preserves version history.
3. Leave the working Cloudflare repository, branch, **root directory `letgoandbe`**, build command and deploy command unchanged. The existing deployment succeeded using `npx wrangler deploy --config ./wrangler.jsonc`; there is no reason to change it. Keep Workers Free. Cloudflare should build automatically after the commit. Check successful deployment and open https://letgoandbe.org. If an old installed PWA still appears, close its tabs/app and reopen after the new worker installs. Test using a fresh private browser window too.
4. Try the Meditation Space, day/night appearance, voice preview, Test chime, journal save/export/delete, influence exercise, and the written AI fallback. Do not activate production AI yet. `https://letgoandbe.org/api/status` should report disabled. Follow `docs/AI-AND-SAFETY.md` for the separate protected staging pilot when ready. Do not edit the source to turn it on. The root for staging must match the existing nested directory too. Production AI is deliberately disabled; do not add staging credentials to production. A new free-plan SQLite Durable Object migration is included; verify deploy logs.
5. Read `docs/NARRATION.md` for the one-time recording workflow and `docs/narration-cues.json` for every recording cue. The current version uses device voices, not a verified natural neural voice; the bell and five original synthetic soundscapes are bundled; natural voice recordings are not.

## What's included

- `public/`: responsive app-like hub, guided minute scripts, optional local device voice and synthesized chime, six longer guided scripts, custom quiet timer up to 180 minutes, optional narration voice selector, testable chime, 50 wisdom entries, 30 daily reflections, device-only journal, agency/influence exercise, eight Buddhist learning introductions, adaptive day/night landscape, printable companion, day/evening appearance, share control, manifest and offline service worker. Four destinations, five illustrated environments, optional 4/0/5/0 visual guidance, reusable soundscapes, and guided local reflection. No accounts or analytics. Install support varies by browser; on iPhone use Safari Share > Add to Home Screen. Offline files require a successful initial online visit; AI needs internet. No conversation caching.
- `src/`: Worker and portable MONK.AI prompt. Model chosen by `AI_MODEL`. The existing ChatGPT plugin is not embedded.
- `docs/`: charter, continuity, AI pilot and testing.
- `tests/`: mocked server tests and content tests. Optional local developer commands `npm install`, `npm test`, `npm run dev`.

Deployment and future updates: commit whole changed files to the existing repository, never splice code fragments. GitHub records each version; Cloudflare can deploy pushes. Keep a ZIP backup. When changing offline assets increment the cache name in `public/sw.js`. Check both fresh and already-installed clients.

Official docs: https://developers.cloudflare.com/workers/ci-cd/builds/ ; https://developers.cloudflare.com/workers/configuration/routing/custom-domains/ ; https://developers.cloudflare.com/workers/wrangler/environments/ ; https://developers.cloudflare.com/workers/configuration/cloudflare-access/ ; https://developers.cloudflare.com/workers-ai/platform/pricing/

Brand mark: Returning Light, the original generated open brushstroke artwork, cropped and resized for the website, favicon and app icons. The earlier simplified mark.svg is retained for compatibility, not used as the primary logo. No legal clearance or guarantee of uniqueness; review similar marks before wider commercial use.

## 0.3.1 maintenance update
Requests a screen wake lock during active meditation, releases it on pause/reset/finish, and no longer pauses the countdown when the tab is hidden. The countdown uses a wall-clock deadline while the page remains loaded. Device speech and the closing chime cannot be guaranteed when the device is locked or the browser suspends the page. Test on real devices. Continuous recorded tracks are the next step. No AI configuration changed.

## v0.4
See docs/MIDDLE-WAY.md for the proposed funding approach and docs/AI-AND-SAFETY.md for the protected pilot. No live AI, memberships or microphone features activated. Journal is one saved text in browser storage only, unencrypted; save is explicit and export/delete supported. No journal content intentionally included in model requests. The reflection wizard holds optional answers in page memory only. Do not use sensitive personal details in testing.

## v0.4.1 — visual refinement
Balanced home grid, simple empty speech-bubble mark, separate meditation scene and timer panels. Existing audio and AI configuration unchanged. MONK AUM replacement awaits a licensed vocal source and listening approval; target loop is 10 seconds of chant including reverb, 5 seconds of silence.

## v0.5 — audio-ready draft
See `docs/V0.5-RELEASE.md` for new controls, audio production commands, explicit release limitations and testing. Natural Oliver tracks and vocal AUM remain pending approval; live AI remains off.

## v0.5.5 — audio continuity and AI review candidate
See `docs/V0.5.5-RELEASE.md` for short sound-and-bell pilot tracks, smoother loops, phrase pauses and real-phone test steps; see `docs/PILOT-REVIEW.md` for synthetic live-model evaluation and protected staging. No actual Oliver narration or licensed AUM voice is included. Keep production AI off. Use the existing nested `letgoandbe` repository root and commit message `v0.5.5 - Audio continuity and private AI review`. No build configuration changes.

## v0.5.6 — vocal AUM audition
See docs/V0.5.6-RELEASE.md. This candidate includes licensed vocal AUM, replaces AUM preset bell tracks, and prevents missed fallback bells on unlock. Natural narration and real-device validation remain outstanding. Production AI unchanged.

## v0.6 recorded-audio release
See [release notes](docs/V0.6-RELEASE.md). Production assets are now bundled; no live TTS or AI usage for preset meditation playback. Public AI remains disabled.
