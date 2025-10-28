import hmac, hashlib
from app.routes import verify_signature

def test_verify_signature():
    secret = 'mysecret'
    body = b'hello world'
    sig = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    assert verify_signature(secret, body, sig) is True
