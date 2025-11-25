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
                gray = int(0.299 * r + 0.587 * g + 0.114 * b)
                pixels.append(gray)
            
            return width, height, pixels
    except Exception as e:
        print(f"Erreur: {e}")
        return None, None, None

def detect_edges_sobel(pixels, width, height):
    edges = []
    
    sobel_x = [[-1, 0, 1],
               [-2, 0, 2],
               [-1, 0, 1]]
    
    sobel_y = [[-1, -2, -1],
               [0, 0, 0],
               [1, 2, 1]]
    
    for y in range(1, height - 1):
        for x in range(1, width - 1):
            region = []
            for dy in range(-1, 2):
                for dx in range(-1, 2):
                    idx = (y + dy) * width + (x + dx)
                    region.append(pixels[idx])
            
            gx = 0
            for i in range(9):
                gx += region[i] * sobel_x[i // 3][i % 3]
            
            gy = 0
            for i in range(9):
                gy += region[i] * sobel_y[i // 3][i % 3]
            
            magnitude = int((gx * gx + gy * gy) ** 0.5)
            magnitude = min(255, max(0, magnitude))
            
            edges.append(magnitude)
    
    edge_image = [0] * (width * height)
    for y in range(1, height - 1):
        for x in range(1, width - 1):
            edge_image[y * width + x] = edges[(y - 1) * (width - 2) + (x - 1)]
    
    return edge_image

def detect_edges_simple(pixels, width, height, threshold=100):
    edges = [0] * (width * height)
    
    for y in range(height - 1):
        for x in range(width - 1):
            current = pixels[y * width + x]
            right = pixels[y * width + (x + 1)]
            bottom = pixels[(y + 1) * width + x]
            
            diff_h = abs(current - right)
            diff_v = abs(current - bottom)
            
            edge_value = max(diff_h, diff_v)
            if edge_value > threshold:
                edges[y * width + x] = 255
            else:
                edges[y * width + x] = 0
    
    return edges

def extract_contours(input_path, output_path, method='sobel'):
    try:
        with open(input_path, 'rb') as f:
            image_data = f.read()
        
        if image_data[:2] != b'P6' and image_data[:2] != b'P3':
            print("Erreur: Format PPM attendu")
            return
        
        width, height, pixels = read_ppm_file(input_path)
        
        if pixels is None:
            print("Erreur: Impossible de lire l'image")
            return
        
        print(f"Image chargee: {width}x{height}")
        
        if method == 'sobel':
            print("Detection contours (Sobel)...")
            edges = detect_edges_sobel(pixels, width, height)
        else:
            print("Detection contours (Simple)...")
            edges = detect_edges_simple(pixels, width, height)
        
        temp_ppm = output_path.replace('.jpg', '.ppm').replace('.jpeg', '.ppm')
        if temp_ppm == output_path:
            temp_ppm = output_path + '.ppm'
        
        with open(temp_ppm, 'wb') as f:
            f.write(f"P6\n{width} {height}\n255\n".encode())
            for edge_value in edges:
                f.write(bytes([edge_value, edge_value, edge_value]))
        
        print(f"Contours sauvegarde: {temp_ppm}")
        
        try:
            from PIL import Image
            ppm_img = Image.open(temp_ppm)
            ppm_img.save(output_path, 'JPEG', quality=95)
            print(f"Image sauvegardee: {output_path}")
        except ImportError:
            print(f"PIL non disponible")
        except Exception as e:
            print(f"Erreur: {e}")
        
    except FileNotFoundError:
        print(f"Erreur: Fichier introuvable '{input_path}'")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python edge_detector.py <image> <sortie> [methode]")
        print("Methodes: sobel (defaut) ou simple")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        method = sys.argv[3] if len(sys.argv) > 3 else 'sobel'
        extract_contours(input_file, output_file, method)
