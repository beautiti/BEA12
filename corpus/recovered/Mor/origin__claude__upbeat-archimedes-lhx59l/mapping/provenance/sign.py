#!/usr/bin/env python3
"""Ed25519 signature over the raw data and the derivation chain (owner: "קריפטוגרפיה זה חתימה").
sign  : sign.py sign <private_key.pem> <file>...   -> <file>.sig (raw 64-byte signature, hex)   [key generated if missing]
verify: sign.py verify <public_key.pem> <file>...  -> OK / BAD per file
The signed message is the file's bytes. Public key: signing_public_key.pem (in this folder). The private key is NOT in the repository."""
import sys, os
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature
mode, key, files = sys.argv[1], sys.argv[2], sys.argv[3:]
if mode == 'sign':
    if not os.path.exists(key):
        k = Ed25519PrivateKey.generate()
        open(key, 'wb').write(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        os.chmod(key, 0o600)
    k = serialization.load_pem_private_key(open(key, 'rb').read(), None)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'signing_public_key.pem'), 'wb').write(
        k.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))
    for f in files:
        sig = k.sign(open(f, 'rb').read()); open(os.path.basename(f) + '.sig', 'w').write(sig.hex() + '\n'); print('signed', f)
else:
    pk = serialization.load_pem_public_key(open(key, 'rb').read())
    for f in files:
        try: pk.verify(bytes.fromhex(open(os.path.basename(f) + '.sig').read().strip()), open(f, 'rb').read()); print('OK ', f)
        except InvalidSignature: print('BAD', f)
