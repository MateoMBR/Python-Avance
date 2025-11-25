import sys
from PIL import Image

def test_color_conversions(image_path):
    """Teste les conversions couleur ↔ noir et blanc"""
    
    print(f"🔄 Conversion de: {image_path}")
    print("-" * 50)
    
    # Étape 1: Convertir couleur → noir et blanc
    print("\n1️⃣  Conversion COULEUR → NOIR & BLANC")
    ppm_bw = "../output/test_image_bw.ppm"
    jpeg_bw = "../output/test_image_bw.jpeg"
    
    # Convertir en PPM pour colortobw
    Image.open(image_path).save(ppm_bw)
    print(f"   ✓ Sauvegardé en PPM: {ppm_bw}")
    
    # Utiliser colortobw.py
    import subprocess
    result = subprocess.run([sys.executable, "colortobw.py", ppm_bw, jpeg_bw], 
                          capture_output=True, text=True)
    print(f"   {result.stdout.strip()}")
    
    # Étape 2: Reconvertir noir et blanc → couleur
    print("\n2️⃣  Conversion NOIR & BLANC → COULEUR")
    ppm_colored = "../output/test_image_colored.ppm"
    jpeg_colored = "../output/test_image_colored.jpeg"
    
    # Convertir JPEG en PPM
    Image.open(jpeg_bw).save(ppm_colored)
    print(f"   ✓ Sauvegardé en PPM: {ppm_colored}")
    
    # Utiliser bwtocolor.py
    result = subprocess.run([sys.executable, "bwtocolor.py", ppm_colored, jpeg_colored],
                          capture_output=True, text=True)
    print(f"   {result.stdout.strip()}")
    
    print("\n" + "=" * 50)
    print("✅ RÉSUMÉ:")
    print(f"   Original:     {image_path}")
    print(f"   Noir & blanc: {jpeg_bw}")
    print(f"   Colorisé:     {jpeg_colored}")
    print("=" * 50)

if __name__ == "__main__":
    test_color_conversions("../input/yoann.jpeg")
