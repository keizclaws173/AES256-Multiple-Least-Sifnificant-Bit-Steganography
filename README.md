# E2EE Security Framework: AES-256 & MLSB Steganography

**Author:** ZakyKeizar

## Project Summary
This repository contains a proof-of-concept (PoC) for an advanced security framework that integrates **Advanced Encryption Standard-256 (AES-256)** and **Multiple Least Significant Bit (MLSB)** steganography. It is designed to safely embed confidential information within media files, establishing a robust architecture for End-to-End Encryption (E2EE) protocols.

## Academic Context
This mini-project is an extraction of the undergraduate thesis research titled:
*"Kriptografi Advanced Encryption Standard-256 dan Steganografi Multiple Least Significant Bit dalam End-to-End Encryption"* at Universitas Pendidikan Indonesia.

## Key Features & Architecture
1. **Cryptographic Layer (AES-256 & SHA):** 
   - Utilizes SHA-256 to generate secure 256-bit keys.
   - Encrypts plaintext messages using AES-256 (Cipher Block Chaining mode) to ensure high-level data confidentiality.
2. **Steganography Layer (MLSB):** 
   - Embeds the AES-encrypted ciphertext into image media files (e.g., PNG).
   - Utilizes the Multiple Least Significant Bit (MLSB) method to increase payload capacity while maintaining the visual integrity of the cover image.
3. **Extraction & Decryption:**
   - Accurately extracts the hidden bits from the stego-image.
   - Decrypts the payload back into the original plaintext using the symmetric AES key.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** `pycryptodome` (for AES-256 cryptography), `opencv-python` / `numpy` (for image processing and bitwise operations).
