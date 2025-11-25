import sys

def read_ppm_file(input_path):
    try:
        with open(input_path, 'rb') as f:
            magic = f.read(2).decode()
            if magic not in ['P6', 'P3']:
                return None, None, None
            
            f.read(1)
            width_str = b''
            height_str = b''
            
            while True:
                char = f.read(1)
                if char in [b' ', b'\n', b'\t']:
                    break
                width_str += char
            
            while True:
                char = f.read(1)
                if char in [b' ', b'\n', b'\t']:
                    break
                height_str += char
            
            width = int(width_str)
            height = int(height_str)
            
            maxval_str = b''
            while True:
                char = f.read(1)
                if char in [b' ', b'\n', b'\t']:
                    break
                maxval_str += char
            
            pixels = []
            for _ in range(height * width):
                r = f.read(1)[0]
                g = f.read(1)[0]
                b = f.read(1)[0]
                pixels.append((r, g, b))
            
            return width, height, pixels
    except Exception as e:
        print(f"Erreur: {e}")
        return None, None, None

def grayscale_to_color(gray_value):
    if gray_value < 32:
        return (64, 0, 128)
    elif gray_value < 64:
        r = int(gray_value)
        b = int(128 + gray_value)
        return (r, 0, b)
    elif gray_value < 96:
        g = int((gray_value - 64) * 2)
        return (0, g, 255)
    elif gray_value < 128:
        r = 0
        g = int(128 + (gray_value - 96) * 3)
        b = 255
        return (r, min(255, g), b)
    elif gray_value < 160:
        r = 0
        g = 255
        b = int(255 - (gray_value - 128) * 2)
        return (r, g, max(0, b))
    elif gray_value < 192:
        r = int((gray_value - 160) * 4)
        g = 255
        b = 0
        return (r, g, b)
    elif gray_value < 224:
        r = 255
        g = int(255 - (gray_value - 192) * 3)
        b = 0
        return (r, max(0, g), b)
    else:
        r = 255
        g = int((255 - gray_value) * 3)
        b = int((255 - gray_value) * 1.5)
        return (r, max(0, g), max(0, b))

def convert_grayscale_to_color_manual(input_path, output_path):
    try:
        with open(input_path, 'rb') as f:
            image_data = f.read()
        
        if image_data[:2] == b'P6' or image_data[:2] == b'P3':
            width, height, pixels = read_ppm_file(input_path)
            
            if pixels is None:
                print("Erreur: Impossible de lire l'image")
                return
            
            colored_pixels = []
            for r, g, b in pixels:
                gray = (r + g + b) // 3
                colored = grayscale_to_color(gray)
                colored_pixels.append(colored)
            
            temp_ppm = output_path.replace('.jpg', '.ppm').replace('.jpeg', '.ppm')
            if temp_ppm == output_path:
                temp_ppm = output_path + '.ppm'
            
            with open(temp_ppm, 'wb') as f:
                f.write(f"P6\n{width} {height}\n255\n".encode())
                for r, g, b in colored_pixels:
                    f.write(bytes([r, g, b]))
            
            try:
                from PIL import Image
                ppm_img = Image.open(temp_ppm)
                ppm_img.save(output_path, 'JPEG')
                print(f"Image convertie: {output_path}")
            except ImportError:
                print(f"Image sauvegardee: {temp_ppm}")
            except Exception as e:
                print(f"Erreur: {e}")
        else:
            print("Erreur: Format non reconnu")
        
    except FileNotFoundError:
        print(f"Erreur: Fichier introuvable '{input_path}'")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python bwtocolor.py <image_noir_blanc> <image_sortie>")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        convert_grayscale_to_color_manual(input_file, output_file)
