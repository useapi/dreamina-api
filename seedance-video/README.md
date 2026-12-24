# Seedance 2.5 and 2.0 video — Dreamina API batch generation (Node.js)

Batch-generate Seedance 2.5 and 2.0 video with your [Dreamina subscription](https://dreamina.capcut.com/pricing/dreamina-price) through the [Dreamina API](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) by [useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

Full walkthrough: [How to Generate AI Video with Seedance 2.5 and 2.0 via the Dreamina API](https://useapi.net/docs/articles/dreamina-bash?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api)

Videos made with this API, on YouTube: [Selfie Situation • Seedance 2.0](https://youtube.com/shorts/TYlg9cVyNy4) · [A Very Talented Man • Seedance 2.0](https://youtube.com/shorts/AZKeOy4u1t4) · [Smoking is bad for you • Seedance 2.0](https://youtube.com/shorts/22wkkVyn4Xk)

`dreamina.mjs` reads prompts from `prompts.json`, uploads any first/last-frame images, submits each job to [`POST /videos`](https://useapi.net/docs/api-dreamina-v1/post-dreamina-videos?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), polls [`GET /videos/{jobid}`](https://useapi.net/docs/api-dreamina-v1/get-dreamina-videos-jobid?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), and downloads every finished MP4.

## Prerequisites

- [Node.js](https://nodejs.org) v21 or newer (no dependencies to install — uses built-in `fetch`)
- A useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api)
- A connected [Dreamina account](https://useapi.net/docs/start-here/setup-dreamina?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) email

## Usage

```bash
node ./dreamina.mjs <API_TOKEN> <EMAIL> [PROMPTS_FILE]
```

`PROMPTS_FILE` defaults to `prompts.json`. The script looks the account up by email before submitting.

## Prompts

`prompts.json` is an array of prompt objects — `prompt` is the only required field; the default model is `seedance-2.0`. Other models include `seedance-2.5`, `seedance-2.5-flash`, `seedance-2.5-draft`, `seedance-2.0-fast` and `seedance-2.0-mini` on both regions, `seedance-1.5-pro` and `seedance-1.0-mini` (US only), and `seedance-2.6`, `seedance-2.6-flash`, `seedance-1.0-fast`, `happyhorse-1.1`, `happywan`, `happywan-prime`, `wan-3.0`, `wan-3.0-prime`, `omni-flash-1.2`, `omni-flash-1.1`, `pixverse-v7` and `muse-video-2` (CA only). `resolution` takes `360p`, `480p`, `720p`, `1080p`, `2k` or `4k`, depending on the model. To turn a draft into full quality, see [`seedance-draft/`](../seedance-draft). For image-to-video, set the first/last-frame image to a local file path (uploaded for you). Every supported parameter is documented on [POST /videos](https://useapi.net/docs/api-dreamina-v1/post-dreamina-videos?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api). Local image paths in `prompts.json` are inputs you supply — they are not included in this repo. To make a finished video larger, see [POST /videos/upscale](https://useapi.net/docs/api-dreamina-v1/post-dreamina-videos-upscale?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), and to dub it, [POST /audio](https://useapi.net/docs/api-dreamina-v1/post-dreamina-audio?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

---

Support: [Discord](https://discord.gg/w28uK3cnmF) · [Telegram](https://t.me/use_api) · [YouTube](https://www.youtube.com/@useapi-net)
