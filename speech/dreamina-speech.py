#!/usr/bin/env python3
"""Turn a list of texts into speech with the Dreamina API by useapi.net: ElevenLabs, MiniMax Speech, Seed Audio and Seed TTS.
Docs: https://useapi.net/docs/api-dreamina-v1/post-dreamina-speech

Usage: python3 ./dreamina-speech.py <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]
       python3 ./dreamina-speech.py <API_TOKEN> [ACCOUNT] --voices      lists the voices, free

Reads prompts.json, finds each voice by its name (GET /speech/voices), sends every text (POST /speech),
polls each job (GET /audio/{jobid}) and downloads every sound file. Standard library only.
ACCOUNT is the email of a connected Dreamina account, or US:email / CA:email. Needed only with more than one account.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = 'https://api.useapi.net/v1/dreamina'
DEFAULT_MODEL = 'elevenlabs-v4'
POLL_SECONDS = 10
# Some servers refuse Python's default User-Agent.
AGENT = {'User-Agent': 'dreamina-speech.py'}

ARGS = [a for a in sys.argv[1:] if a != '--voices']
LIST_ONLY = '--voices' in sys.argv
if not ARGS:
    sys.exit('Usage: python3 ./dreamina-speech.py <API_TOKEN> [ACCOUNT] [PROMPTS_FILE | --voices]')
TOKEN = ARGS[0]
ACCOUNT_ARG = ARGS[1] if len(ARGS) > 1 and ARGS[1] else None
PROMPTS_FILE = os.path.abspath(ARGS[2] if len(ARGS) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompts.json'))


def call(method, path, body=None):
    """Returns (status, parsed JSON answer)."""
    headers = {**AGENT, 'Authorization': f'Bearer {TOKEN}'}
    data = None
    if body is not None:
        headers['Content-Type'] = 'application/json'
        data = json.dumps(body).encode()
    req = urllib.request.Request(f'{API}{path}', data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            return res.status, json.loads(res.read() or b'{}')
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b'{}')
        except ValueError:
            return e.code, {}


def download(url, file):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT)) as res, open(file, 'wb') as f:
        f.write(res.read())


def refused(what, status, body):
    """The API's own text for a refused request."""
    return RuntimeError(f'{what}: {status} {body.get("error") or json.dumps(body)}')


def pick_account():
    status, body = call('GET', '/accounts')
    if status >= 300:
        raise refused('GET /accounts', status, body)
    accounts = list(body.values())
    if ACCOUNT_ARG:
        found = [a for a in accounts if a['account'] == ACCOUNT_ARG] or [a for a in accounts if a.get('email') == ACCOUNT_ARG]
    else:
        found = accounts if len(accounts) == 1 else []
    if not found:
        raise RuntimeError(f'Name one of your Dreamina accounts: {", ".join(a["account"] for a in accounts)}')
    return found[0]['account']


def get_voices(account):
    status, body = call('GET', f'/speech/voices?account={urllib.parse.quote(account, safe="")}')
    if status >= 300:
        raise refused('GET /speech/voices', status, body)
    # Your own voices work with every model except seed-tts.
    return body['voices'] + [{**v, 'own': True} for v in body.get('cloned') or []]


def fits(voice, model):
    return model != 'seed-tts' if voice.get('own') else model in voice['models']


def voice_id(voices, model, name):
    """"voice" in prompts.json is a name from the list. Left out: the first voice that works with the model."""
    for v in voices:
        if fits(v, model) and (not name or v['name'].lower() == name.lower()):
            return v['voice_id']
    wanted = f'"{name}" ' if name else ''
    raise RuntimeError(f'No voice {wanted}for {model} on this account. Run with --voices to see the list.')


def with_voice(voices, model, part):
    """{ voice, text } -> { voice_id, text }. An item may also name a voice_id itself."""
    rest = {k: v for k, v in part.items() if k != 'voice'}
    return rest if rest.get('voice_id') else {**rest, 'voice_id': voice_id(voices, model, part.get('voice'))}


def prepare(item, voices, account):
    model = item.get('model') or DEFAULT_MODEL
    if not item.get('conversation'):
        return {**with_voice(voices, model, item), 'model': model, 'account': account}
    return {**item, 'model': model, 'account': account, 'conversation': [with_voice(voices, model, p) for p in item['conversation']]}


def submit(body):
    """Speech uses credits, so a request is sent again only on 429, when nothing was started."""
    for attempt in range(1, 21):
        status, job = call('POST', '/speech', body)
        if status == 429 and attempt < 20:
            print(f'  {job.get("error") or 429}: waiting {POLL_SECONDS} s ({attempt})')
            time.sleep(POLL_SECONDS)
            continue
        if status >= 300:
            raise refused('POST /speech', status, job)
        return job


def poll(jobid):
    while True:
        status, job = call('GET', f'/audio/{urllib.parse.quote(jobid, safe="")}')
        if status >= 300:
            raise refused('GET /audio', status, job)
        if job['status'] in ('completed', 'failed'):
            return job
        time.sleep(POLL_SECONDS)


def main():
    account = pick_account()
    voices = get_voices(account)
    if LIST_ONLY:
        for v in voices:
            print(' | '.join(x for x in (v['name'], v.get('language'), v.get('gender'), 'your own voice' if v.get('own') else ' '.join(v['models'])) if x))
        print(f'{len(voices)} voices on {account}')
        return 0

    with open(PROMPTS_FILE, encoding='utf-8') as f:
        items = json.load(f)
    print(f'{len(items)} text(s) from {PROMPTS_FILE} on {account}')
    # Every voice is looked up before the first request, so a wrong name costs nothing.
    bodies = [prepare(item, voices, account) for item in items]

    failed = 0
    for i, body in enumerate(bodies, 1):
        try:
            job = submit(body)
            print(f'#{i} {body["model"]}, {(job.get("response") or {}).get("forecastCost", "?")} credits, job {job["jobid"]}')
            done = poll(job['jobid'])
            if done['status'] == 'failed':
                raise RuntimeError(f'failed: {done.get("error")} (code {done.get("code")})')
            for n, sound in enumerate(done['response']['audio'], 1):
                file = os.path.join(os.path.dirname(PROMPTS_FILE), f'dreamina-speech-{i}-{n}.{sound.get("format") or "mp3"}')
                download(sound['audioUrl'], file)
                print(f'  {sound["durationMs"] / 1000:.1f} s: {file}')
        except (RuntimeError, OSError) as e:
            print(f'#{i} {e}', file=sys.stderr)
            failed = 1
    return failed


if __name__ == '__main__':
    try:
        sys.exit(main())
    except RuntimeError as e:
        sys.exit(str(e))
