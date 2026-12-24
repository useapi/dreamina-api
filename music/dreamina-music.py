#!/usr/bin/env python3
"""Make songs and instrumentals with the Dreamina API by useapi.net: MiniMax Music 3.0, Mureka V8 and ElevenLabs Music v2.5.
Docs: https://useapi.net/docs/api-dreamina-v1/post-dreamina-music

Usage: python3 ./dreamina-music.py <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]

Reads prompts.json, sends every song (POST /music), polls each job (GET /audio/{jobid}) and downloads
every sound file, with the lyrics of a song in a text file next to it. Standard library only.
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
POLL_SECONDS = 10
# Some servers refuse Python's default User-Agent.
AGENT = {'User-Agent': 'dreamina-music.py'}
# Without a "model" in prompts.json, the account's country decides.
DEFAULT_MODEL = {'CA': 'minimax-music-3.0', 'US': 'elevenlabs-music-2.5'}

if len(sys.argv) < 2:
    sys.exit('Usage: python3 ./dreamina-music.py <API_TOKEN> [ACCOUNT] [PROMPTS_FILE]')
TOKEN = sys.argv[1]
ACCOUNT_ARG = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None
PROMPTS_FILE = os.path.abspath(sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompts.json'))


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
    return found[0]


def submit(body):
    """Music uses credits, so a request is sent again only on 429, when nothing was started."""
    for attempt in range(1, 21):
        status, job = call('POST', '/music', body)
        if status == 429 and attempt < 20:
            print(f'  {job.get("error") or 429}: waiting {POLL_SECONDS} s ({attempt})')
            time.sleep(POLL_SECONDS)
            continue
        if status >= 300:
            raise refused('POST /music', status, job)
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
    picked = pick_account()
    account = picked['account']
    with open(PROMPTS_FILE, encoding='utf-8') as f:
        items = json.load(f)
    print(f'{len(items)} song(s) from {PROMPTS_FILE} on {account}')

    failed = 0
    for i, item in enumerate(items, 1):
        try:
            body = {**item, 'model': item.get('model') or DEFAULT_MODEL[picked['region']], 'account': account}
            job = submit(body)
            print(f'#{i} {body["model"]}, {(job.get("response") or {}).get("forecastCost", "?")} credits, job {job["jobid"]}')
            done = poll(job['jobid'])
            if done['status'] == 'failed':
                raise RuntimeError(f'failed: {done.get("error")} (code {done.get("code")})')
            for n, song in enumerate(done['response']['audio'], 1):
                base = os.path.join(os.path.dirname(PROMPTS_FILE), f'dreamina-music-{i}-{n}')
                file = f'{base}.{song.get("format") or "mp3"}'
                download(song['audioUrl'], file)
                if song.get('lyrics'):
                    with open(f'{base}.txt', 'w', encoding='utf-8') as f:
                        f.write(f'{song.get("title") or ""}\n\n{song["lyrics"]}\n')
                print(f'  {song.get("title") or "untitled"}, {round(song["durationMs"] / 1000)} s: {file}')
        except (RuntimeError, OSError) as e:
            print(f'#{i} {e}', file=sys.stderr)
            failed = 1
    return failed


if __name__ == '__main__':
    try:
        sys.exit(main())
    except RuntimeError as e:
        sys.exit(str(e))
