# Task 2: Secure File Exchange Using RSA + AES

## Goal
Show how to securely send a file from Alice to Bob using hybrid encryption:
- AES-256 to encrypt the file (fast and secure).
- RSA to encrypt the AES key (secure key exchange).

---

## Steps

### 1. RSA Key Generation (Bob)
- Generate RSA key pair (`public.pem`, `private.pem`).
- Public key is shared with Alice; private key stays with Bob.

### 2. File Encryption (Alice)
- Alice encrypts `alice_message.txt` with AES-256 (random key + IV).
- AES key is encrypted using Bob's public RSA key.
- Outputs: `encrypted_file.bin` (file) + `aes_key_encrypted.bin` (key).

### 3. File Decryption (Bob)
- Bob decrypts the AES key using his RSA private key.
- Uses the AES key + IV to decrypt the file.
- Outputs: `decrypted_message.txt`.

### 4. Integrity Check
- Compute SHA-256 hash of both original and decrypted files.
- If hashes match → file was not tampered with.

---

## AES vs RSA
- **AES**: Much faster, good for encrypting large files (symmetric key).  
- **RSA**: Slower, ideal for encrypting small data like keys (asymmetric key).  
- **Hybrid**: Combines both for speed + strong security, widely used in SSL/TLS.

---

## Files Generated
- `alice_message.txt` (original)  
- `encrypted_file.bin` (AES encrypted)  
- `aes_key_encrypted.bin` (RSA encrypted AES key)  
- `decrypted_message.txt` (decrypted file)  
- `public.pem` / `private.pem` (RSA key pair)
