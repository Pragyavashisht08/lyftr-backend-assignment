import hmac
import hashlib

def verify_signature(secret: str, body: bytes, signature: str) -> bool:
    """
    signature expected as hex digest (common) OR 'sha256=<hex>' (GitHub style).
    We'll accept both to be robust unless the PDF strictly defines one format.
    """
    sig = signature.strip()

    if sig.startswith("sha256="):
        sig = sig.split("=", 1)[1].strip()

    if not sig:
        return False

    expected = hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, sig)
