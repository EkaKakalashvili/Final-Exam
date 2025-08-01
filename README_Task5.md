# Task 5: Hashing Tool

## Goal
Create a simple tool to generate and verify file hashes using algorithms like SHA-256, SHA-512, and MD5.

---

## Steps
1. Input a file path and select algorithm (SHA-256, SHA-512, or MD5).
2. Generate hash of file contents.
3. Optionally verify integrity by comparing two hashes.

---

## Why Hashing?
- Ensures **integrity**: Detects file changes/tampering.
- Used in **password storage** (non-reversible).
- Validates **file downloads** (checksum verification).

---

## Example Usage
```bash
python task5_hash_tool.py
```
Select option `1` to generate a hash:
```
SHA256 hash: 9b74c9897bac770ffc029102a200c5de
```

Select option `2` to verify hash:
```
Integrity verified: Hashes match!
```

---

## Files Generated
- `task5_hash_tool.py` – hashing script
- `hash_results.txt` – example output hashes
