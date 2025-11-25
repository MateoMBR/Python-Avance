import sys
import os
from PIL import Image

def encrypt_with_image_key(image_path, key_image_path, output_path):
    try:
        img = Image.open(image_path)
        img = img.convert('RGB')
        
        key_img = Image.open(key_image_path)
        key_img = key_img.convert('RGB')
        
        pixels = list(img.getdata())
        key_pixels = list(key_img.getdata())
        width, height = img.size
        key_width, key_height = key_img.size
        
        encrypted_pixels = []
        for idx, (r, g, b) in enumerate(pixels):
            key_idx = idx % len(key_pixels)
            kr, kg, kb = key_pixels[key_idx]
            
            r_enc = (r + kr) % 256
            g_enc = (g + kg) % 256
            b_enc = (b + kb) % 256
            
            encrypted_pixels.append((r_enc, g_enc, b_enc))
        
        encrypted_img = Image.new('RGB', (width, height))
        encrypted_img.putdata(encrypted_pixels)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        encrypted_img.save(output_path, 'JPEG', quality=95)
        
        print(f"Image cryptee avec cle image: {output_path}")
        
    except FileNotFoundError as e:
        print(f"Erreur: Fichier introuvable '{e.filename}'")
    except Exception as e:
        print(f"Erreur: {e}")

def decrypt_with_image_key(image_path, key_image_path, output_path):
    try:
        img = Image.open(image_path)
        img = img.convert('RGB')
        
        key_img = Image.open(key_image_path)
        key_img = key_img.convert('RGB')
        
        pixels = list(img.getdata())
        key_pixels = list(key_img.getdata())
        width, height = img.size
        key_width, key_height = key_img.size
        
        decrypted_pixels = []
        for idx, (r, g, b) in enumerate(pixels):
            key_idx = idx % len(key_pixels)
            kr, kg, kb = key_pixels[key_idx]
            
            r_dec = (r - kr) % 256
            g_dec = (g - kg) % 256
            b_dec = (b - kb) % 256
            
            decrypted_pixels.append((r_dec, g_dec, b_dec))
        
        decrypted_img = Image.new('RGB', (width, height))
        decrypted_img.putdata(decrypted_pixels)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        decrypted_img.save(output_path, 'JPEG', quality=95)
        
        print(f"Image decryptee avec cle image: {output_path}")
        
    except FileNotFoundError as e:
        print(f"Erreur: Fichier introuvable '{e.filename}'")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python image_crypto.py <mode> <image> <image_key>")
        print("Mode: encrypt ou decrypt")
        print("Exemple: python image_crypto.py encrypt ../input/bwmoon.jpg ../input/fuji.jpg")
    else:
        mode = sys.argv[1]
        image_file = sys.argv[2]
        key_image_file = sys.argv[3]
        
        if mode == "encrypt":
            base_name = os.path.basename(image_file).replace('.jpg', '').replace('.jpeg', '')
            output_file = f"../output/{base_name}_encrypted_imgkey.jpg"
            encrypt_with_image_key(image_file, key_image_file, output_file)
        elif mode == "decrypt":
            base_name = os.path.basename(image_file).replace('_encrypted_imgkey', '').replace('.jpg', '').replace('.jpeg', '')
            output_file = f"../output/{base_name}_decrypted_imgkey.jpg"
            decrypt_with_image_key(image_file, key_image_file, output_file)
        else:
            print("Mode invalide! Utilisez 'encrypt' ou 'decrypt'")
