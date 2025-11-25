import sys
from PIL import Image

def test_edge_detection(image_path):
    """Teste la détection de contours"""
    
    print(f"🔍 Détection de contours: {image_path}")
    print("-" * 50)
    
    # Convertir l'image en PPM
    ppm_input = "../output/test_image.ppm"
    Image.open(image_path).save(ppm_input)
    print(f"✓ Image convertie en PPM: {ppm_input}")
    
    # Test 1: Méthode Sobel
    print("\n1️⃣  Détection Sobel (contours précis)")
    jpeg_sobel = "../output/contours_sobel.jpeg"
    
    import subprocess
    result = subprocess.run([sys.executable, "edge_detector.py", ppm_input, jpeg_sobel, "sobel"],
                          capture_output=True, text=True)
    print(f"   {result.stdout.strip()}")
    
    # Test 2: Méthode simple
    print("\n2️⃣  Détection simple (basique)")
    jpeg_simple = "../output/contours_simple.jpeg"
    
    result = subprocess.run([sys.executable, "edge_detector.py", ppm_input, jpeg_simple, "simple"],
                          capture_output=True, text=True)
    print(f"   {result.stdout.strip()}")
    
    print("\n" + "=" * 50)
    print("✅ RÉSUMÉ:")
    print(f"   Original:       {image_path}")
    print(f"   Contours Sobel: {jpeg_sobel}")
    print(f"   Contours Simple: {jpeg_simple}")
    print("=" * 50)

if __name__ == "__main__":
    test_edge_detection("../input/fuji.jpg")
