# Task 4: Email Encryption & Signature Simulation

## Goal
Simulate secure email communication by:
- Generating RSA keys
- Signing a message
- Verifying the signature
- Encrypting the message
- Decrypting the message

---

## Steps

### 1. Key Generation
Created RSA key pair:
- `private_key.pem` (kept secret by sender/receiver)
- `public_key.pem` (shared for verification and encryption)

### 2. Digital Signature
- Signed message using private key with SHA-256 + PSS.
- Signature saved in `signature.bin`.

### 3. Signature Verification
- Verified signature with public key.
- Confirms message authenticity and integrity.

### 4. Message Encryption
- Encrypted message using public key with OAEP + SHA-256.
- Encrypted output saved in `encrypted_message.bin`.

### 5. Message Decryption
- Decrypted encrypted message using private key.
- Recovered original message in `decrypted_message.txt`.

---

## Why This Matters
- **Signature**: Proves sender identity and message integrity.
- **Encryption**: Protects message confidentiality.
- **Hybrid use**: Mirrors real email security protocols (PGP/S-MIME).

---

## Files Generated
- `private_key.pem`
- `public_key.pem`
- `signature.bin`
- `encrypted_message.bin`
- `decrypted_message.txt`
