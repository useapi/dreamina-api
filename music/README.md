# MiniMax Music 3.0, Mureka V8 and ElevenLabs Music songs with the Dreamina API (Node.js and Python)

Make songs from your own lyrics or from a description, and instrumentals, with MiniMax Music 3.0, Mureka V8 and ElevenLabs Music v2.5 through the [Dreamina API](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) by [useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), on your own [Dreamina subscription](https://dreamina.capcut.com/pricing/dreamina-price).

`dreamina-music.mjs` (Node.js) and `dreamina-music.py` (Python) do the same thing. Each sends every song of `prompts.json` to [POST /music](https://useapi.net/docs/api-dreamina-v1/post-dreamina-music?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), polls [GET /audio/`jobid`](https://useapi.net/docs/api-dreamina-v1/get-dreamina-audio-jobid?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) until the job is done, and saves the sound as `dreamina-music-<song>-<file>.mp3`, with the title and the lyrics in a `.txt` file next to it.

## Prerequisites

- [Node.js](https://nodejs.org) v21 or newer or [Python](https://www.python.org) 3.x (neither has any dependencies to install)
- A useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api)
- A connected [Dreamina account](https://useapi.net/docs/start-here/setup-dreamina?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) with a paid plan

## Usage

```bash
node ./dreamina-music.mjs <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
# or, equivalently, with Python:
python3 ./dreamina-music.py <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
```

`ACCOUNT` is the email of a connected Dreamina account, or `US:<email>` / `CA:<email>`. You need it only with more than one account.

## Prompts

`prompts.json` is an array of request bodies for [POST /music](https://useapi.net/docs/api-dreamina-v1/post-dreamina-music?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api):

- `prompt`: the style, the mood, the instruments and the tempo.
- `lyrics`: your own words, with section names such as `[Verse]` and `[Chorus]`.
- `vocal_gender`: `female` or `male`.
- `instrumental`: `true` for music without a voice.
- `model`: left out, the script takes the model of the account's country, `minimax-music-3.0` on Canada accounts and `elevenlabs-music-2.5` on US accounts. The ready `prompts.json` names `minimax-music-3.0`, so on a US account change it.

| Model | Accounts | Dreamina credits for a song |
|---|---|---|
| `minimax-music-3.0` | Canada | 50 |
| `mureka-v8` | Canada | 16 with your own lyrics, 105 without |
| `elevenlabs-music-2.5` | US | 100 |

Listen to songs from this call:

- [Stay A While](https://media.useapi.net/dreamina/2026-12-20-seed-audio-article/song-minimax-stay-a-while.mp3) (MP3, 1:19), the request in `prompts.json`, on MiniMax Music 3.0
- [Post-Rain Garden](https://media.useapi.net/dreamina/2026-12-20-seed-audio-article/song-mureka-post-rain-garden.mp3) (MP3, 3:40), on Mureka V8, which wrote the words itself. The `prompt`: "Gentle piano and strings, a hopeful slow song about a garden after rain, soft female voice"

Which fields each model takes, and how long the texts can be, is on [POST /music](https://useapi.net/docs/api-dreamina-v1/post-dreamina-music?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api). To make songs on a Mureka or MiniMax account of your own, see [mureka-api](https://github.com/useapi/mureka-api) and [minimax-api](https://github.com/useapi/minimax-api).

---

Support: [Discord](https://discord.gg/w28uK3cnmF) · [Telegram](https://t.me/use_api) · [YouTube](https://www.youtube.com/@useapi-net)
