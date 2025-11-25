import sys
import os
from PIL import Image

def encrypt_image(input_path, output_path, key):
    try:
        img = Image.open(input_path)
        img = img.convert('RGB')
        
        pixels = list(img.getdata())
        width, height = img.size
        
        key_bytes = [ord(c) for c in key]
        key_len = len(key_bytes)
        
        encrypted_pixels = []
        for idx, (r, g, b) in enumerate(pixels):
            key_val = key_bytes[idx % key_len]
            
            r_enc = (r + key_val) % 256
            g_enc = (g + key_val) % 256
            b_enc = (b + key_val) % 256
            
            encrypted_pixels.append((r_enc, g_enc, b_enc))
        
        encrypted_img = Image.new('RGB', (width, height))
        encrypted_img.putdata(encrypted_pixels)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        encrypted_img.save(output_path, 'JPEG', quality=95)
        
        print(f"Image cryptee: {output_path}")
        
    except FileNotFoundError:
        print(f"Erreur: Fichier introuvable '{input_path}'")
    except Exception as e:
        print(f"Erreur: {e}")

def decrypt_image(input_path, output_path, key):
    try:
        img = Image.open(input_path)
        img = img.convert('RGB')
        
        pixels = list(img.getdata())
        width, height = img.size
        
        key_bytes = [ord(c) for c in key]
        key_len = len(key_bytes)
        
        decrypted_pixels = []
        for idx, (r, g, b) in enumerate(pixels):
            key_val = key_bytes[idx % key_len]
            
            r_dec = (r - key_val) % 256
            g_dec = (g - key_val) % 256
            b_dec = (b - key_val) % 256
            
            decrypted_pixels.append((r_dec, g_dec, b_dec))
        
        decrypted_img = Image.new('RGB', (width, height))
        decrypted_img.putdata(decrypted_pixels)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        decrypted_img.save(output_path, 'JPEG', quality=95)
        
        print(f"Image decryptee: {output_path}")
        return True
        
    except FileNotFoundError:
        print(f"Erreur: Fichier introuvable '{input_path}'")
        return False
    except Exception as e:
        print(f"Erreur: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python cryptographie.py <mode> <image> <key>")
        print("Mode: encrypt ou decrypt")
        print("Exemple: python cryptographie.py encrypt ../input/image.jpg SECRET")
    else:
        mode = sys.argv[1]
        image_file = sys.argv[2]
        key = sys.argv[3]
        
        if mode == "encrypt":
            base_name = os.path.basename(image_file).replace('.jpg', '').replace('.jpeg', '')
            output_file = f"../output/{base_name}_encrypted.jpg"
            encrypt_image(image_file, output_file, key)
        elif mode == "decrypt":
            base_name = os.path.basename(image_file).replace('_encrypted', '').replace('.jpg', '').replace('.jpeg', '')
            output_file = f"../output/{base_name}_decrypted.jpg"
            decrypt_image(image_file, output_file, key)
        else:
            print("Mode invalide! Utilisez 'encrypt' ou 'decrypt'")
