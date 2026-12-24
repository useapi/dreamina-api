#!/usr/bin/env node
// Turn a list of texts into speech with the Dreamina API by useapi.net: ElevenLabs, MiniMax Speech, Seed Audio and Seed TTS.
// Docs: https://useapi.net/docs/api-dreamina-v1/post-dreamina-speech
//
// Usage: node ./dreamina-speech.mjs <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
//        node ./dreamina-speech.mjs <API_TOKEN> [ACCOUNT] --voices      lists the voices, free
//
// Reads prompts.json, finds each voice by its name (GET /speech/voices), sends every text (POST /speech),
// polls each job (GET /audio/{jobid}) and downloads every sound file.
// ACCOUNT is the email of a connected Dreamina account, or US:email / CA:email. Needed only with more than one account.

import { readFile, writeFile } from 'node:fs/promises'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const API = 'https://api.useapi.net/v1/dreamina'
const DEFAULT_MODEL = 'elevenlabs-v4'
const POLL_SECONDS = 10

const args = process.argv.slice(2)
const listOnly = args.includes('--voices')
const [token, accountArg, promptsArg] = args.filter(a => a !== '--voices')
if (!token) {
  console.error('Usage: node ./dreamina-speech.mjs <API_TOKEN> [ACCOUNT] [PROMPTS_FILE | --voices]')
  process.exit(1)
}
const promptsFile = resolve(promptsArg ?? fileURLToPath(new URL('./prompts.json', import.meta.url)))
const sleep = s => new Promise(r => setTimeout(r, s * 1000))

const call = async (method, path, json) => {
  const res = await fetch(`${API}${path}`, {
    method,
    headers: { Authorization: `Bearer ${token}`, ...(json ? { 'Content-Type': 'application/json' } : {}) },
    body: json ? JSON.stringify(json) : undefined,
  })
  return { status: res.status, ok: res.ok, body: await res.json().catch(() => ({})) }
}
// The API's own text for a refused request.
const refused = (what, { status, body }) => new Error(`${what}: ${status} ${body.error ?? JSON.stringify(body)}`)

const pickAccount = async () => {
  const res = await call('GET', '/accounts')
  if (!res.ok) throw refused('GET /accounts', res)
  const accounts = Object.values(res.body)
  const found = accountArg
    ? accounts.find(a => a.account === accountArg) ?? accounts.find(a => a.email === accountArg)
    : accounts.length === 1 ? accounts[0] : undefined
  if (!found) throw new Error(`Name one of your Dreamina accounts: ${accounts.map(a => a.account).join(', ')}`)
  return found.account
}

const getVoices = async account => {
  const res = await call('GET', `/speech/voices?account=${encodeURIComponent(account)}`)
  if (!res.ok) throw refused('GET /speech/voices', res)
  // Your own voices work with every model except seed-tts.
  return [...res.body.voices, ...(res.body.cloned ?? []).map(v => ({ ...v, own: true }))]
}

const fits = (voice, model) => voice.own ? model !== 'seed-tts' : voice.models.includes(model)

// "voice" in prompts.json is a name from the list. Left out: the first voice that works with the model.
const voiceId = (voices, model, name) => {
  const wanted = name?.toLowerCase()
  const found = voices.find(v => fits(v, model) && (!wanted || v.name.toLowerCase() === wanted))
  if (!found) throw new Error(`No voice ${name ? `"${name}" ` : ''}for ${model} on this account. Run with --voices to see the list.`)
  return found.voice_id
}

// { voice, text } -> { voice_id, text }. An item may also name a voice_id itself.
const withVoice = (voices, model, { voice, ...rest }) =>
  rest.voice_id ? rest : { ...rest, voice_id: voiceId(voices, model, voice) }

const prepare = (item, voices, account) => {
  const model = item.model ?? DEFAULT_MODEL
  if (!item.conversation) return { ...withVoice(voices, model, item), model, account }
  return { ...item, model, account, conversation: item.conversation.map(part => withVoice(voices, model, part)) }
}

// Speech uses credits, so a request is sent again only on 429, when nothing was started.
const submit = async body => {
  for (let attempt = 1; ; attempt++) {
    const res = await call('POST', '/speech', body)
    if (res.status === 429 && attempt < 20) {
      console.log(`  ${res.body.error ?? 429}: waiting ${POLL_SECONDS} s (${attempt})`)
      await sleep(POLL_SECONDS)
      continue
    }
    if (!res.ok) throw refused('POST /speech', res)
    return res.body
  }
}

const poll = async jobid => {
  for (;;) {
    const res = await call('GET', `/audio/${encodeURIComponent(jobid)}`)
    if (!res.ok) throw refused('GET /audio', res)
    if (res.body.status === 'completed' || res.body.status === 'failed') return res.body
    await sleep(POLL_SECONDS)
  }
}

const main = async () => {
  const account = await pickAccount()
  const voices = await getVoices(account)
  if (listOnly) {
    for (const v of voices) console.log([v.name, v.language, v.gender, v.own ? 'your own voice' : v.models.join(' ')].filter(Boolean).join(' | '))
    return console.log(`${voices.length} voices on ${account}`)
  }

  const items = JSON.parse(await readFile(promptsFile, 'utf8'))
  console.log(`${items.length} text(s) from ${promptsFile} on ${account}`)
  // Every voice is looked up before the first request, so a wrong name costs nothing.
  const bodies = items.map(item => prepare(item, voices, account))

  for (const [i, body] of bodies.entries()) {
    try {
      const job = await submit(body)
      console.log(`#${i + 1} ${body.model}, ${job.response?.forecastCost ?? '?'} credits, job ${job.jobid}`)
      const done = await poll(job.jobid)
      if (done.status === 'failed') throw new Error(`failed: ${done.error} (code ${done.code})`)
      for (const [n, sound] of done.response.audio.entries()) {
        const file = resolve(dirname(promptsFile), `dreamina-speech-${i + 1}-${n + 1}.${sound.format ?? 'mp3'}`)
        const res = await fetch(sound.audioUrl)
        if (!res.ok) throw new Error(`download: ${res.status}`)
        await writeFile(file, Buffer.from(await res.arrayBuffer()))
        console.log(`  ${(sound.durationMs / 1000).toFixed(1)} s: ${file}`)
      }
    } catch (e) {
      console.error(`#${i + 1} ${e.message}`)
      process.exitCode = 1
    }
  }
}

main().catch(e => { console.error(e.message); process.exit(1) })
