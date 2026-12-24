# ElevenLabs, MiniMax Speech and Seed Audio text to speech with the Dreamina API (Node.js and Python)

Turn a list of texts into speech with ElevenLabs v4 and v3, MiniMax Speech 2.8, Seed Audio and Seed TTS through the [Dreamina API](https://useapi.net/docs/api-dreamina-v1?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) by [useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), on your own [Dreamina subscription](https://dreamina.capcut.com/pricing/dreamina-price). One voice can read a text, or up to ten parts can make a conversation in one sound file.

`dreamina-speech.mjs` (Node.js) and `dreamina-speech.py` (Python) do the same thing. Each finds the voices you name with [GET /speech/voices](https://useapi.net/docs/api-dreamina-v1/get-dreamina-speech-voices?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), sends every text of `prompts.json` to [POST /speech](https://useapi.net/docs/api-dreamina-v1/post-dreamina-speech?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), polls [GET /audio/`jobid`](https://useapi.net/docs/api-dreamina-v1/get-dreamina-audio-jobid?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) until the job is done, and saves the sound as `dreamina-speech-<text>-<file>.mp3`.

## Prerequisites

- [Node.js](https://nodejs.org) v21 or newer or [Python](https://www.python.org) 3.x (neither has any dependencies to install)
- A useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api)
- A connected [Dreamina account](https://useapi.net/docs/start-here/setup-dreamina?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api) with a paid plan. A free Canada account can use `seed-tts-3.0` and `seed-tts`.

## Usage

```bash
node ./dreamina-speech.mjs <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
node ./dreamina-speech.mjs <API_TOKEN> [ACCOUNT] --voices
# or, equivalently, with Python:
python3 ./dreamina-speech.py <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
python3 ./dreamina-speech.py <API_TOKEN> [ACCOUNT] --voices
```

`ACCOUNT` is the email of a connected Dreamina account, or `US:<email>` / `CA:<email>`. You need it only with more than one account. `--voices` prints every voice of that account with the models it works with, and costs nothing.

## Prompts

`prompts.json` is an array of request bodies for [POST /speech](https://useapi.net/docs/api-dreamina-v1/post-dreamina-speech?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), with one addition: `voice` takes a voice by its name, and the script looks up its `voice_id`. The same voice has another id on US and Canada accounts, so a name works on both.

- `text`: the words to speak. ElevenLabs and Seed TTS 3.0 read expression tags in square brackets, such as `[laughs]` or `[excited]`. MiniMax reads them in round brackets, such as `(laughs)`.
- `voice`: a name from `--voices`, or the name of a [voice you cloned](https://useapi.net/docs/api-dreamina-v1/post-dreamina-speech-voices?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api). Left out, the first voice that works with the model speaks. You can also send a `voice_id` yourself.
- `conversation`: up to ten parts, each with a `voice` and a `text`, in place of `text` and `voice`. On `elevenlabs-v4` and `elevenlabs-v3`.
- `model`: `elevenlabs-v4` when left out.
- `environment`, `background_noise`, `emotion`, `speed` and the rest, model by model: [POST /speech](https://useapi.net/docs/api-dreamina-v1/post-dreamina-speech?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

## What it costs

| Model | Accounts | Dreamina credits |
|---|---|---|
| `elevenlabs-v4`, `elevenlabs-v3` | US and Canada | US: 2 for each started 100 characters. Canada: 3 |
| `minimax-speech-2.8-hd` | Canada | 2 for each started 100 characters |
| `minimax-speech-2.8-turbo` | Canada | 1 for each started 100 characters |
| `seed-tts-3.0` | Canada, also free accounts | 4 for each started 1,000 characters |
| `seed-tts` | Canada, also free accounts | 1 for each started 100 characters |
| `seed-audio-1.5` | Canada | 34 for a minute of speech. The account needs 204 free credits when the job starts |
| `seed-audio-1.0` | Canada | 15 for a request |

The two texts in `prompts.json` cost 4 credits on a US account and 6 on a Canada account. The texts of a conversation are counted together. [Listen to the conversation](https://media.useapi.net/dreamina/2026-12-23-speech-example/dreamina-elevenlabs-v3-conversation.mp3) (MP3, 4 seconds), here made with `elevenlabs-v3`, a cloned second voice and no `environment`. API access is a flat [useapi.net subscription](https://useapi.net/docs/subscription?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api), with no charge for each call from us.

To dub a video, change its music or make a sound from a description, see [How to Dub a Video and Change Its Music with the Seed Audio 1.5 API](https://useapi.net/docs/articles/seed-audio-1-5-api?utm_source=github.com&utm_medium=referral&utm_campaign=dreamina-api).

---

Support: [Discord](https://discord.gg/w28uK3cnmF) · [Telegram](https://t.me/use_api) · [YouTube](https://www.youtube.com/@useapi-net)
