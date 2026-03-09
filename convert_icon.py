from PIL import Image
import os

img_path = r"C:\Users\Selcukf\.gemini\antigravity\brain\e9f6727f-437f-42e0-a7d8-9f2189a98684\app_icon_design_1773084512122.png"
if os.path.exists(img_path):
    img = Image.open(img_path)
    
    # Ensure it's RGBA
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
        
    width, height = img.size
    size = min(width, height)
    img = img.crop(((width - size) // 2, (height - size) // 2, (width + size) // 2, (height + size) // 2))
    img.save("app_icon.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (32, 32)])
    print("Icon saved successfully.")
else:
    print("PNG image not found.")
