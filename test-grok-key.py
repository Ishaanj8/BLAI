import json
import ssl
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

env_path = Path('.env')
if not env_path.exists():
    raise SystemExit('.env not found')
lines = env_path.read_text().splitlines()
env = {}
for line in lines:
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    if '=' not in line:
        continue
    key, value = line.split('=', 1)
    env[key] = value
api_key = env.get('VITE_GROK_API_KEY')
url = env.get('VITE_GROK_API_BASE_URL', 'https://api.x.ai/v1')
model = env.get('VITE_GROK_MODEL', 'grok-4-0709')

print('Using API key prefix:', api_key[:4] if api_key else 'None')
print('Using endpoint:', url)
print('Using model:', model)

payload = {
    'model': model,
    'messages': [{'role': 'user', 'content': 'Hello'}],
    'max_completion_tokens': 10,
    'temperature': 0.0
}
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json'
}
req = Request(f'{url}/chat/completions', data=json.dumps(payload).encode('utf-8'), headers=headers)
ctx = ssl._create_unverified_context()
try:
    with urlopen(req, context=ctx) as resp:
        body = resp.read().decode('utf-8')
        print('status', resp.status)
        print('body', body)
except HTTPError as err:
    print('status', err.code)
    print('body', err.read().decode('utf-8'))
except URLError as err:
    print('url error', err.reason)
