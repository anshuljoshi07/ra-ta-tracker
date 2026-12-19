"""Encrypt the tracker data for a public GitHub Pages copy.
Usage: python3 encrypt_data.py plain_data.json "your passphrase"   -> writes data.json (encrypted)
Requires: pip install cryptography"""
import sys, json, os, base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
src, pw = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read(); json.loads(raw)
salt, iv, it = os.urandom(16), os.urandom(12), 250000
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it).derive(pw.encode())
ct = AESGCM(key).encrypt(iv, raw, None)
b = lambda x: base64.b64encode(x).decode()
json.dump({'enc': 1, 'iter': it, 'salt': b(salt), 'iv': b(iv), 'data': b(ct)}, open('data.json', 'w'))
print('wrote data.json', len(ct), 'bytes')
