# Task 1: Encrypted Messaging App Prototype

## Goal
Build a simple encrypted messaging system using **hybrid encryption**:
- AES-256 for encrypting the actual message (fast, secure).
- RSA for encrypting the AES key (secure key exchange).

This combines the speed of symmetric encryption with the security of asymmetric encryption.

---

## Encryption Flow (Step-by-Step)

### 1. RSA Key Generation (User A)
- User A generates a **2048-bit RSA key pair**.
- The **private key** stays secret with User A.
- The **public key** is shared with User B.

### 2. AES Message Encryption (User B)
- User B writes the secret message in `message.txt`.
- A **random 256-bit AES key** and **16-byte IV** are generated.
- The message is encrypted with AES (CFB mode) → `encrypted_message.bin`.

### 3. RSA Encryption of AES Key (User B)
- The AES key is encrypted using **User A’s RSA public key**.
- This produces `aes_key_encrypted.bin`.

### 4. Decryption Process (User A)
- User A decrypts the AES key using their **RSA private key**.
- User A uses the decrypted AES key + IV to decrypt the message.
- Result is saved as `decrypted_message.txt` (matches original).

---

## Files Generated
- `message.txt` – original plaintext message  
- `public_key.pem` – User A’s RSA public key  
- `private_key.pem` – User A’s RSA private key  
- `encrypted_message.bin` – AES-encrypted message (with IV)  
- `aes_key_encrypted.bin` – RSA-encrypted AES key  
- `decrypted_message.txt` – decrypted original message  

---

## Why Hybrid Encryption?
- **AES** is much faster than RSA for large data.  
- **RSA** is ideal for securely sharing small secrets like keys.  
- Combining them gives **speed + security**: widely used in SSL/TLS and modern messaging apps.
