#!/usr/bin/env node
// Make songs and instrumentals with the Dreamina API by useapi.net: MiniMax Music 3.0, Mureka V8 and ElevenLabs Music v2.5.
// Docs: https://useapi.net/docs/api-dreamina-v1/post-dreamina-music
//
// Usage: node ./dreamina-music.mjs <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
//
// Reads prompts.json, sends every song (POST /music), polls each job (GET /audio/{jobid}) and downloads
// every sound file, with the lyrics of a song in a text file next to it.
// ACCOUNT is the email of a connected Dreamina account, or US:email / CA:email. Needed only with more than one account.

import { readFile, writeFile } from 'node:fs/promises'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const API = 'https://api.useapi.net/v1/dreamina'
const POLL_SECONDS = 10
// Without a "model" in prompts.json, the account's country decides.
const DEFAULT_MODEL = { CA: 'minimax-music-3.0', US: 'elevenlabs-music-2.5' }

const [token, accountArg, promptsArg] = process.argv.slice(2)
if (!token) {
  console.error('Usage: node ./dreamina-music.mjs <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]')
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
  return found
}

// Music uses credits, so a request is sent again only on 429, when nothing was started.
const submit = async body => {
  for (let attempt = 1; ; attempt++) {
    const res = await call('POST', '/music', body)
    if (res.status === 429 && attempt < 20) {
      console.log(`  ${res.body.error ?? 429}: waiting ${POLL_SECONDS} s (${attempt})`)
      await sleep(POLL_SECONDS)
      continue
    }
    if (!res.ok) throw refused('POST /music', res)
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
  const { account, region } = await pickAccount()
  const items = JSON.parse(await readFile(promptsFile, 'utf8'))
  console.log(`${items.length} song(s) from ${promptsFile} on ${account}`)

  for (const [i, item] of items.entries()) {
    try {
      const body = { ...item, model: item.model ?? DEFAULT_MODEL[region], account }
      const job = await submit(body)
      console.log(`#${i + 1} ${body.model}, ${job.response?.forecastCost ?? '?'} credits, job ${job.jobid}`)
      const done = await poll(job.jobid)
      if (done.status === 'failed') throw new Error(`failed: ${done.error} (code ${done.code})`)
      for (const [n, song] of done.response.audio.entries()) {
        const base = resolve(dirname(promptsFile), `dreamina-music-${i + 1}-${n + 1}`)
        const res = await fetch(song.audioUrl)
        if (!res.ok) throw new Error(`download: ${res.status}`)
        await writeFile(`${base}.${song.format ?? 'mp3'}`, Buffer.from(await res.arrayBuffer()))
        if (song.lyrics) await writeFile(`${base}.txt`, `${song.title ?? ''}\n\n${song.lyrics}\n`)
        console.log(`  ${song.title ?? 'untitled'}, ${Math.round(song.durationMs / 1000)} s: ${base}.${song.format ?? 'mp3'}`)
      }
    } catch (e) {
      console.error(`#${i + 1} ${e.message}`)
      process.exitCode = 1
    }
  }
}

main().catch(e => { console.error(e.message); process.exit(1) })
