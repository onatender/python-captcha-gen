


import random
import string

text = ''.join(random.choices(string.ascii_letters + string.digits, k=5))

def save_as_captcha(text):
    import random
    import math
    from PIL import Image, ImageDraw, ImageFont
    
    width, height = 150, 60
    # RGBA ana görsel (beyaz arka plan)
    img = Image.new('RGBA', (width, height), color=(255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("arial.ttf", 45)
    except IOError:
        font = ImageFont.load_default()
        
    # Her harfin yüksekliğini, boyutunu ve konumunu ayrı ayrı rastgele belirle
    x_offset = 10
    for char in text:
        # Her harf için rastgele font boyutu (35-52 arası)
        try:
            char_size = random.randint(35, 52)
            char_font = ImageFont.truetype("arial.ttf", char_size)
        except IOError:
            char_font = ImageFont.load_default()
            
        # Harf bazlı dikey kaydırma (0 ile 15 arası rastgele)
        y_offset = random.randint(0, 15)
        d.text((x_offset, y_offset), char, fill='black', font=char_font)
        
        # Harfler arası mesafe (boyuta göre hafif ölçekli)
        x_offset += random.randint(23, 30)
    
    # Çarpıklık (Distortion) Efekti - Parametreler her seferinde farklı
    distorted_img = Image.new('RGBA', (width, height), color=(255, 255, 255, 255))
    pixels = distorted_img.load()
    source_pixels = img.load()
    
    amplitude = random.uniform(2, 6)
    frequency = random.uniform(0.04, 0.12)
    phase_shift = random.uniform(0, math.pi * 2) # Başlangıç noktası da rastgele olsun
    
    for x in range(width):
        for y in range(height):
            new_y = int(y + amplitude * math.sin(x * frequency + phase_shift))
            if 0 <= new_y < height:
                pixels[x, new_y] = source_pixels[x, y]
    
    # 7-8 adet Rastgele Şekil Ekle
    overlay = Image.new('RGBA', (width, height), (255, 255, 255, 0))
    draw_overlay = ImageDraw.Draw(overlay)
    
    shape_count = random.randint(7, 8)
    for _ in range(shape_count):
        # Rastgele renk ve saydamlık
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        a = random.randint(50, 130) # Çok koyu olmamalı ki yazı okunsun
        
        # Rastgele koordinatlar
        x1 = random.randint(0, width - 20)
        y1 = random.randint(0, height - 20)
        x2 = x1 + random.randint(10, 40)
        y2 = y1 + random.randint(10, 40)
        
        if random.choice(['ellipse', 'rectangle']) == 'ellipse':
            draw_overlay.ellipse([x1, y1, x2, y2], fill=(r, g, b, a))
        else:
            draw_overlay.rectangle([x1, y1, x2, y2], fill=(r, g, b, a))
    
    # Görselleri birleştir
    combined = Image.alpha_composite(distorted_img, overlay)
    
    # Karınca efekti (noise) ekle - Miktar da rastgele
    final_img = combined.convert('RGB')
    pixels = final_img.load()
    noise_density = random.randint(400, 800)
    for _ in range(noise_density):
        nx = random.randint(0, width - 1)
        ny = random.randint(0, height - 1)
        # Bazen beyaz bazen siyah/gri gürültü
        gray = random.randint(0, 255) if random.random() > 0.5 else random.randint(0, 100)
        pixels[nx, ny] = (gray, gray, gray)
    
    final_img.save('captcha.jpg')
save_as_captcha(text)
