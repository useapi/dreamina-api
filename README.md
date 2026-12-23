# Dreamina API examples (useapi.net)

Runnable examples for the [Dreamina API](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) by [useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), a third-party REST API for [Dreamina](https://dreamina.capcut.com/) (CapCut) by [ByteDance](https://www.bytedance.com/). It uses your [Dreamina subscription](https://dreamina.capcut.com/pricing/dreamina-price): Free, Basic $15, Standard $36, Advanced $79 to $320 or Ultra $520 a month in the US (as of October 2026).

It makes video with Seedance 2.6 and 2.6 Flash (CA only), Seedance 2.5, 2.5 Flash, 2.5 Draft, 2.0, 2.0 Fast and 2.0 Mini, Seedance 1.5 Pro (US only), 1.0 Pro (CA only), 1.0 Mini (US only) and 1.0 Fast (CA only), HappyHorse 1.1 by Alibaba (CA only), Gemini Omni 1.2 Flash and 1.1 Flash by Google (CA only), HappyWan, HappyWan Prime, Wan 3.0 and Wan 3.0 Prime by Tongyi Lab (CA only), PixVerse V7 (CA only), and Muse Video 2 by Meta (CA only), and images with Seedream 5.5, 5.0 Pro, 5.0 Flash, 5.0 Lite (CA only), 4.7 (CA only), 4.6, 4.5, 3.1 (CA only) and 3.0, Nano Banana 3 (CA only), Nano Banana Pro and Nano Banana 2.1, GPT Image 2.6 Flare and Sunburst (CA only), GPT Image 2.5 Flare and Sunburst, GPT Image 2, and Muse Image 2 by Meta (CA only). CA only means a Canada-region Dreamina account, and US only a US one. Seedance 2.5 and the Seedance 2.0 models go up to 4K on both, Seedance 2.6 up to 4K on Canada accounts, and a Seedance 2.5 Draft becomes a 1080p or 4K video.

The video and image examples read a list of prompts from `prompts.json`, submit them through the useapi.net Dreamina API, and download every result, so you can queue a batch and come back to the winners. [`seedance-draft/`](./seedance-draft) makes one draft and its full-quality video. [`images/`](./images) and [`seedance-draft/`](./seedance-draft) ship both a Node.js (`.mjs`) and a Python (`.py`) script, with no dependencies to install.

| Example | What it does | Tutorial |
|---|---|---|
| [`seedance-video/`](./seedance-video) | Batch-generate Seedance 2.5 and 2.0 video: text-to-video and first/last-frame image-to-video | [How to Generate AI Video with Seedance 2.5 and 2.0 via the Dreamina API](https://useapi.net/docs/articles/dreamina-bash?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) |
| [`seedance-draft/`](./seedance-draft) | Make a 480p Seedance 2.5 draft, watch it, then turn the same video into 1080p or 4K (Node.js and Python) | [How to Draft Seedance 2.5 Videos at 480p and Finish Them in 1080p or 4K](https://useapi.net/docs/articles/dreamina-seedance-2-5-draft?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) |
| [`images/`](./images) | Batch-generate Seedream, Nano Banana and GPT Image pictures, with optional reference images (Node.js and Python) | [POST /images](https://useapi.net/docs/api-dreamina-v1/post-dreamina-images?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) |

The same Seedance 2.0 job on Dreamina, PixVerse, Runway and MiniMax, with a sourced price dataset, is in [useapi/seedance-2-api](https://github.com/useapi/seedance-2-api).

## Quick start

You need [Node.js](https://nodejs.org) v21 or newer (no dependencies to install), a useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), and a connected [Dreamina account](https://useapi.net/docs/start-here/setup-dreamina?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) (one [$15/month subscription](https://useapi.net/docs/subscription?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) covers every useapi.net API and 3 Dreamina accounts):

```bash
git clone https://github.com/useapi/dreamina-api.git
cd dreamina-api/seedance-video
node ./dreamina.mjs <API_TOKEN> <EMAIL>
```

Edit `prompts.json` in each folder to queue your own prompts. Every supported parameter is documented on the [POST /videos](https://useapi.net/docs/api-dreamina-v1/post-dreamina-videos?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) and [POST /images](https://useapi.net/docs/api-dreamina-v1/post-dreamina-images?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) endpoint pages.

## MCP server

[![Dreamina MCP connector](https://glama.ai/mcp/connectors/net.useapi/dreamina/badges/score.svg)](https://glama.ai/mcp/connectors/net.useapi/dreamina)

useapi.net also runs a hosted [Model Context Protocol](https://modelcontextprotocol.io) server for Dreamina, so an AI assistant such as the Claude app, ChatGPT, Claude Code, Cursor or VS Code Copilot can use it on your Dreamina accounts. It has 15 tools: Seedance videos from text, first and last frames, keyframes or omni references (images, videos and audio cited in the prompt as `@image1`, `@video1`, `@audio1`), video upscale, a smoother frame rate, a Seedance 2.5 draft rendered in full quality, Seedream, GPT Image and Nano Banana images, uploads, your generation history and running jobs. `unlimited: true` uses Dreamina's Unlimited mode where your plan has it. Nothing to install or run locally.

- Endpoint: `https://api.useapi.net/v1/dreamina/mcp`
- Transport: Streamable HTTP
- Authorization: your useapi.net API token in the `Authorization: Bearer …` header, and an account connected with the [Dreamina setup](https://useapi.net/docs/start-here/setup-dreamina?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api). The Claude app and ChatGPT sign in with OAuth instead.
- Listed in the official MCP Registry as `net.useapi/dreamina`

Claude Code:

```bash
claude mcp add --transport http useapi-dreamina https://api.useapi.net/v1/dreamina/mcp --header "Authorization: Bearer YOUR_API_TOKEN"
```

Cursor, VS Code, Windsurf, the Claude app, ChatGPT and the full tool list: [Dreamina MCP server docs](https://useapi.net/docs/api-dreamina-v1/mcp?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api). useapi.net is a third-party API, not affiliated with Dreamina or ByteDance.

## Use with Claude Code

This repo is also a Claude Code plugin marketplace. The plugin adds the hosted Dreamina MCP server, and reads your token from the `USEAPI_TOKEN` environment variable, so set it before you start Claude Code:

```bash
export USEAPI_TOKEN=user:12345-...      # your useapi.net API token
```

Then, inside Claude Code:

```
/plugin marketplace add useapi/dreamina-api
/plugin install dreamina@useapi-dreamina
```

On Claude Code 2.1.275 or later, `/plugin install dreamina --marketplace useapi/dreamina-api` does both in one step. Run `/mcp` to check that `useapi-dreamina` is connected.

## Use with Gemini CLI

This repo is also a Gemini CLI extension with the same MCP server:

```bash
gemini extensions install https://github.com/useapi/dreamina-api
```

The install asks for your useapi.net API token and keeps it in the system keychain. Change it later with `gemini extensions config useapi-dreamina`, and check the connection with `gemini mcp list`.

## Common questions

<!-- Figures from the Dreamina API overview (useapi.net/docs/api-dreamina-v1), read 2026-10-23, which cites https://docs.byteplus.com/en/docs/ModelArk/1544106 read 2026-10-21 (5 s, 720p, 16:9: Seedance 2.0 Fast $0.60, 2.0 Mini $0.38, 2.0 1080p $1.87), https://docs.byteplus.com/en/docs/ModelArk/2191775 (Seedance runs only with a prepaid resource pack) and https://docs.byteplus.com/en/docs/modelark/seedance-2-5 (no real human faces, up to 30 s per request). Ours: US Advanced $79 / 8,645 credits, Fast 40 cr = $0.37, Mini 25 cr = $0.23. Seedance 2.0 1080p costs $1.86 on Canada Advanced and $1.87 on US Advanced (US runs 1080p and 4K since 2026-10-23), against $1.87, so it is not quoted. Models and regions from the overview's Models table and post-dreamina-videos.md Model Capabilities (Oct 23, 2026 changelog: HappyHorse 1.1 and Wan 3.0 on CA, seedance-1.0-mini US only). The useapi.net subscription is not part of the per-video math. -->

### Does Dreamina have an API?

Yes, through useapi.net. The useapi.net Dreamina API runs Seedance 2.5, 2.5 Flash, 2.0, 2.0 Fast and 2.0 Mini on US and Canada accounts, Seedance 2.6, 2.6 Flash, HappyHorse 1.1, HappyWan, HappyWan Prime, Wan 3.0, Wan 3.0 Prime, Gemini Omni 1.2 and 1.1 Flash, PixVerse V7 and Muse Video 2 on Canada accounts, and Seedream, GPT Image 2.6 and 2.5, Nano Banana 3 and Pro, and Muse Image 2 images over REST on your Dreamina subscription, with no enterprise onboarding or approval. Dreamina itself is a website with no developer API (as of October 2026), and ByteDance's [BytePlus ModelArk](https://docs.byteplus.com/en/docs/ModelArk/1544106) runs Seedance only after you buy a prepaid resource pack.

### How much does the Dreamina API cost?

Through useapi.net, a 5-second Seedance 2.0 Fast video at 720p costs $0.37 on Dreamina Advanced, against $0.60 on ByteDance's [BytePlus ModelArk](https://docs.byteplus.com/en/docs/ModelArk/1544106), and Seedance 2.0 Mini costs $0.23 against $0.38 (as of October 2026). BytePlus also needs a prepaid resource pack before Seedance runs. The [price table](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api#pricing) prices every model.

### Is there a Dreamina API key?

Through useapi.net, you use our [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), since Dreamina issues no API key, and connect your Dreamina account once with its email and password through [Setup Dreamina](https://useapi.net/docs/start-here/setup-dreamina?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), with no BytePlus account and no prepaid token pack. Both regions run Seedance 2.5 and the Seedance 2.0 models, the 2.0 models at the same resolutions, up to 4K. Pick a Canada-region account for Seedance 2.5 Flash, Seedance 2.5 at 4K, Seedance 1.0 Pro and 1.0 Fast, HappyHorse 1.1, Wan 3.0, PixVerse V7 and Muse Video 2, and a US one for Seedance 1.5 Pro. A US or Canadian VPN is needed only to create the account in the browser.

### Is there a Seedance 2.5 API that accepts real faces?

Yes, through useapi.net's Dreamina route, which accepts photographic portraits on Seedance 2.5 and runs long videos of 31 to 180 seconds in one job. ByteDance's own [Seedance 2.5 guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5) says it "does not support directly uploading reference images or videos containing real human faces" and caps clips at 30 seconds (as of October 2026). Send `seedance-2.5` to [POST /videos](https://useapi.net/docs/api-dreamina-v1/post-dreamina-videos?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

### How many Dreamina accounts can I connect?

Through useapi.net, each $15/month subscription covers 3 Dreamina accounts, and each extra $10/month subscription adds 3 more (as of October 2026). Each account runs up to 10 jobs at the same time by default (1 to 50 with `maxJobs`), and a request without an `account` goes to an account with free capacity.

More answers: [Dreamina API questions](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api#questions) and the [Dreamina tutorial FAQ](https://useapi.net/docs/articles/dreamina-bash?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api#frequently-asked-questions).

## Tutorials

- [How to Generate AI Video with Seedance 2.5 and 2.0 via the Dreamina API](https://useapi.net/docs/articles/dreamina-bash?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api): text-to-video and first/last-frame image-to-video on Seedance 2.5 and 2.0
- [How to Draft Seedance 2.5 Videos at 480p and Finish Them in 1080p or 4K](https://useapi.net/docs/articles/dreamina-seedance-2-5-draft?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api): a cheap 480p draft, then the same video in full quality
- [Seedance 2.0 and 2.5 API Pricing: Every Route, Compared](https://useapi.net/docs/articles/seedance-2-api-pricing?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api): the Dreamina route next to PixVerse, Runway, MiniMax and the official API. Video: [Seedance 2.0 with a photo, a reference video and audio, Mini vs Fast vs Standard](https://youtube.com/shorts/apUc3lXrY_4)

## About useapi.net

[useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) is a third-party REST API for AI services. The Dreamina API runs on your [Dreamina subscription](https://dreamina.capcut.com/pricing/dreamina-price), so each video costs its share of the subscription's credits instead of metered developer-API pricing. See the models and prices on the [Dreamina API overview](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) and every service in the [model matrix](https://useapi.net/model-matrix?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

Is Dreamina working right now? See the [status page](https://useapi.net/status?api=dreamina&utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

Visit our [Discord Server](https://discord.gg/w28uK3cnmF) or [Telegram Channel](https://t.me/use_api) for any support questions and concerns.

We regularly post guides and tutorials on the [YouTube Channel](https://www.youtube.com/@useapi-net).

## License

The example code in this repository is released under the [MIT License](./LICENSE). It covers the example scripts only, not the useapi.net service or API.
