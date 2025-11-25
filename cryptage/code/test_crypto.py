import sys
from PIL import Image

def test_encryption(image_path, key):
    print("Test de cryptage d'image JPG")
    print(f"Image: {image_path}")
    print(f"Cle: {key}")
    print("-" * 50)
    
    encrypted_path = "../output/fuji_encrypted.jpg"
    decrypted_path = "../output/fuji_decrypted.jpg"
    
    print("\n1. Cryptage de l'image...")
    import subprocess
    result = subprocess.run([sys.executable, "cryptographie.py", "encrypt", image_path, key],
                          capture_output=True, text=True)
    print(result.stdout.strip())
    
    print("\n2. Decryptage de l'image...")
    result = subprocess.run([sys.executable, "cryptographie.py", "decrypt", encrypted_path, key],
                          capture_output=True, text=True)
    print(result.stdout.strip())
    
    print("\n" + "=" * 50)
    print("Test termine!")
    print(f"Image originale: {image_path}")
    print(f"Image cryptee: {encrypted_path}")
    print(f"Image decryptee: {decrypted_path}")
    print("=" * 50)

if __name__ == "__main__":
    test_encryption("../input/fuji.jpg", "SECRET")

