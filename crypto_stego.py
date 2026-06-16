import hashlib
import numpy as np
import cv2
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64

class E2EESecurityFramework:
    def __init__(self, secret_key):
        """
        Inisialisasi Framework Kriptografi dan Steganografi
        Author: ZakyKeizar
        """
        # SHA-256 untuk memastikan kunci AES selalu 256-bit (32 bytes)
        self.key = hashlib.sha256(secret_key.encode()).digest()

    # ==========================================
    # LAYER 1: CRYPTOGRAPHY (AES-256)
    # ==========================================
    def encrypt_message(self, plaintext):
        """Enkripsi pesan menggunakan AES-256 mode CBC."""
        print("[AES-256] Memulai proses enkripsi...")
        cipher = AES.new(self.key, AES.MODE_CBC)
        iv = cipher.iv
        ciphertext = cipher.encrypt(pad(plaintext.encode(), AES.block_size))
        
        # Gabungkan IV dan Ciphertext agar bisa didekripsi nanti
        encrypted_data = iv + ciphertext
        return encrypted_data

    def decrypt_message(self, encrypted_data):
        """Dekripsi pesan kembali ke Plaintext."""
        print("[AES-256] Memulai proses dekripsi...")
        iv = encrypted_data[:AES.block_size]
        ciphertext = encrypted_data[AES.block_size:]
        
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
        return plaintext.decode()

    # ==========================================
    # LAYER 2: STEGANOGRAPHY (MLSB)
    # ==========================================
    def text_to_binary(self, data):
        """Konversi byte data ke string biner."""
        return ''.join(format(byte, '08b') for byte in data)

    def embed_mlsb(self, image_path, encrypted_data, output_path):
        """Menyisipkan data terenkripsi ke dalam gambar menggunakan Multiple LSB."""
        print("[MLSB] Membaca cover image...")
        image = cv2.imread(image_path)
        
        # Penanda akhir data (End of Message delimiter)
        delimiter = b"====EOF===="
        full_data = encrypted_data + delimiter
        binary_data = self.text_to_binary(full_data)
        
        data_len = len(binary_data)
        data_index = 0
        
        print(f"[MLSB] Menyisipkan {data_len} bits data ke dalam piksel...")
        # Simulasi MLSB: Memanipulasi 2 bit terakhir (Least Significant Bits)
        for row in image:
            for pixel in row:
                for channel in range(3): # B, G, R
                    if data_index < data_len:
                        # Kosongkan 2 bit terakhir, lalu isi dengan 2 bit dari data
                        bit_chunk = binary_data[data_index:data_index+2]
                        # Pad dengan 0 jika sisa bit kurang dari 2
                        if len(bit_chunk) < 2:
                            bit_chunk = bit_chunk.ljust(2, '0')
                            
                        pixel[channel] = (pixel[channel] & ~3) | int(bit_chunk, 2)
                        data_index += 2
                        
        cv2.imwrite(output_path, image)
        print(f"[MLSB] Stego-image berhasil disimpan di: {output_path}")

# ==========================================
# CONTOH EKSEKUSI PROYEK
# ==========================================
if __name__ == "__main__":
    # 1. Setup
    framework = E2EESecurityFramework(secret_key="MySuperSecretKey")
    pesan_rahasia = "Data Medis Pengguna: Tekanan Darah Normal. Privasi sangat dijaga."
    
    # 2. Proses Enkripsi AES-256
    data_terenkripsi = framework.encrypt_message(pesan_rahasia)
    print(f"Hasil Enkripsi (Base64): {base64.b64encode(data_terenkripsi).decode()}\n")
    
    # 3. Proses Steganografi (Asumsi ada gambar bernama 'cover.png' di folder yang sama)
    # framework.embed_mlsb("cover.png", data_terenkripsi, "stego_result.png")
    
    # 4. Simulasi Ekstraksi & Dekripsi (Jika data berhasil diekstrak dari gambar)
    # recovered_encrypted_data = framework.extract_mlsb("stego_result.png")
    pesan_asli = framework.decrypt_message(data_terenkripsi)
    print(f"Pesan berhasil dipulihkan: {pesan_asli}")
