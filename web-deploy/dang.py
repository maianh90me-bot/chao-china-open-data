# Đăng thư mục này lên Firebase Hosting qua REST API.
# python3 dang.py <dự án> <email liên hệ> <apiKey web>   (cần gcloud đã đăng nhập, ví dụ Cloud Shell)
import sys, json, gzip, hashlib, pathlib, subprocess, urllib.request, urllib.error
proj, email, key = sys.argv[1:4]
tok = subprocess.check_output(['gcloud', 'auth', 'print-access-token'], text=True).strip()
API = 'https://firebasehosting.googleapis.com/v1beta1/'
def call(method, url, body=None, raw=None):
    h = {'Authorization': 'Bearer ' + tok, 'X-Goog-User-Project': proj}
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    h['Content-Type'] = 'application/octet-stream' if raw is not None else 'application/json'
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h, method=method)) as r: t = r.read()
    except urllib.error.HTTPError as e: sys.exit(f'LỖI {e.code} {method} {url.split("?")[0]}\n{e.read().decode()[:600]}')
    return json.loads(t) if t.strip() else {}
files, blob = {}, {}
for p in sorted(pathlib.Path(__file__).parent.iterdir()):
    if p.suffix not in ('.html', '.png'): continue
    b = p.read_bytes()
    if p.suffix == '.html': b = b.replace(b'__EMAIL__', email.encode()).replace(b'__APIKEY__', key.encode())
    z = gzip.compress(b, 9, mtime=0); k = hashlib.sha256(z).hexdigest(); files['/' + p.name] = k; blob[k] = z
sec = {'X-Content-Type-Options': 'nosniff', 'X-Frame-Options': 'DENY', 'Referrer-Policy': 'strict-origin-when-cross-origin'}
v = call('POST', f'{API}sites/{proj}/versions', {'config': {'cleanUrls': True, 'trailingSlashBehavior': 'REMOVE', 'headers': [{'glob': '**', 'headers': sec}]}})['name']
r = call('POST', f'{API}{v}:populateFiles', {'files': files})
for k in r.get('uploadRequiredHashes', []): call('POST', f"{r['uploadUrl']}/{k}", raw=blob[k])
call('PATCH', f'{API}{v}?update_mask=status', {'status': 'FINALIZED'})
print('XONG', call('POST', f'{API}sites/{proj}/releases?versionName={v}')['name'], len(files), 'tệp')
