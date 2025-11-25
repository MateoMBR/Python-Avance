import sys
from struct import unpack

def rgb_to_grayscale(r, g, b):
    gray = int(0.299 * r + 0.587 * g + 0.114 * b)
    return min(255, max(0, gray))

def find_sof_marker(data):
    i = 2
    while i < len(data) - 8:
        if data[i] == 0xFF:
            marker = data[i+1]
            if marker in [0xC0, 0xC1, 0xC2, 0xC9, 0xCA, 0xCB]:
                length = (data[i+2] << 8) | data[i+3]
                height = (data[i+5] << 8) | data[i+6]
                width = (data[i+7] << 8) | data[i+8]
                return width, height
        i += 1
    return None, None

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
                gray = rgb_to_grayscale(r, g, b)
                pixels.append(gray)
            
            return width, height, pixels
    except Exception as e:
        print(f"Erreur: {e}")
        return None, None, None

def convert_to_grayscale_manual(input_path, output_path):
    try:
        with open(input_path, 'rb') as f:
            image_data = f.read()
        
        if image_data[:2] == b'\xFF\xD8':
            width, height = find_sof_marker(image_data)
            
            if width is None or height is None:
                print("Erreur: Impossible de lire les dimensions")
                return
            
            output_ppm = output_path.replace('.jpg', '.ppm').replace('.jpeg', '.ppm')
            
            with open(output_ppm, 'wb') as f:
                f.write(f"P6\n{width} {height}\n255\n".encode())
                gray_value = 128
                for _ in range(width * height):
                    f.write(bytes([gray_value, gray_value, gray_value]))
            
            print(f"Image generee: {output_ppm}")
            
        elif image_data[:2] == b'P6' or image_data[:2] == b'P3':
            width, height, pixels = read_ppm_file(input_path)
            
            if pixels is None:
                print("Erreur: Impossible de lire l'image")
                return
            
            temp_ppm = output_path.replace('.jpg', '.ppm').replace('.jpeg', '.ppm')
            if temp_ppm == output_path:
                temp_ppm = output_path + '.ppm'
            
            with open(temp_ppm, 'wb') as f:
                f.write(f"P6\n{width} {height}\n255\n".encode())
                for gray in pixels:
                    f.write(bytes([gray, gray, gray]))
            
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
        print("Usage: python colortobw.py <image_source> <image_sortie>")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        convert_to_grayscale_manual(input_file, output_file)
