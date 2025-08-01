# Task 4 - Step 3: Verify signature using RSA public key
# Receiver uses public key to check that message wasn't altered

from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

# Load public key
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Original message (must match signed message)
message = b"Confidential exam email message"

# Load signature
with open("signature.bin", "rb") as f:
    signature = f.read()

try:
    public_key.verify(
        signature,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("Signature verified successfully!")
except Exception:
    print("Signature verification failed!")
