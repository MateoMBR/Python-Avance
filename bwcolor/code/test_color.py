from PIL import Image
import os

# Créer une image de test colorée (100x100 pixels)
img = Image.new('RGB', (100, 100), color='red')
# Ajouter une zone bleu
img.paste(Image.new('RGB', (50, 50), color='blue'), (50, 0))
# Ajouter une zone verte
img.paste(Image.new('RGB', (50, 50), color='green'), (0, 50))

# Sauvegarder l'image test
test_img_path = "test_image.jpg"
img.save(test_img_path)
print(f"✓ Image de test créée: {test_img_path}")

# Tester la conversion
from color import convert_to_grayscale

output_path = "test_output.jpg"
convert_to_grayscale(test_img_path, output_path)

# Vérifier que le fichier a été créé
if os.path.exists(output_path):
    print("✓ Conversion réussie!")
else:
    print("✗ Erreur lors de la conversion")
