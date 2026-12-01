import os, cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def extract_alpha(img, is_framed=True):
    arr = np.array(img.convert('RGB'))
    h, w = arr.shape[:2]
    max_c = np.max(arr, axis=2)
    
    # Exterior connected dark regions from image perimeter
    dark = (max_c < 22).astype(np.uint8)
    num_labels, labels = cv2.connectedComponents(dark)
    perimeter = np.concatenate([labels[0, :], labels[-1, :], labels[:, 0], labels[:, -1]])
    border_labels = set(np.unique(perimeter))
    
    exterior = np.zeros((h, w), dtype=np.uint8)
    for lbl in border_labels:
        if lbl != 0:
            exterior[labels == lbl] = 255
            
    # For framed images, find the outer bounding box of the frame to prevent any exterior bleed
    alpha = (255 - exterior).astype(np.float32)
    
    # Soft anti-aliasing on the exterior border transition (2px)
    alpha = cv2.GaussianBlur(alpha, (5, 5), 0)
    
    # Preserve star motes / spice dust on the exterior
    # If a pixel in the exterior region has brightness > 25, keep it with scaled alpha
    glow_alpha = np.clip((max_c.astype(np.float32) - 15) * 3.5, 0, 255)
    final_alpha = np.where(exterior > 0, np.maximum(alpha, glow_alpha), 255.0)
    final_alpha = np.clip(final_alpha, 0, 255).astype(np.uint8)
    
    rgba = np.dstack([arr, final_alpha])
    return Image.fromarray(rgba, 'RGBA')

source_dir = '/Users/ibraheembokhari/.gemini/antigravity/brain/f0da6a70-0f3d-4c10-8d53-629ed5a5b2ee'
img1 = Image.open(os.path.join(source_dir, 'dunesday_sovereign_leviathan_1796008052246.jpg'))
rgba1 = extract_alpha(img1)

# Target Printful Canvas: 4200 x 5600 at 350 DPI
TARGET_W, TARGET_H = 4200, 5600
canvas = Image.new('RGBA', (TARGET_W, TARGET_H), (0, 0, 0, 0))

# Scale artwork to fit proportionally inside 3800 x 4400
art_w, art_h = rgba1.size
scale = min(3800 / art_w, 4400 / art_h)
new_w, new_h = int(art_w * scale), int(art_h * scale)
rgba1_scaled = rgba1.resize((new_w, new_h), Image.Resampling.LANCZOS)

# Slight unsharp mask to crisp edges for 350 DPI print
rgba1_scaled = rgba1_scaled.filter(ImageFilter.UnsharpMask(radius=1.5, percent=120, threshold=3))

# Position artwork centered near top
art_x = (TARGET_W - new_w) // 2
art_y = 180
canvas.paste(rgba1_scaled, (art_x, art_y), rgba1_scaled)

# Add Typography below artwork
draw = ImageDraw.Draw(canvas)
font_title = ImageFont.truetype('/System/Library/Fonts/Supplemental/Didot.ttc', 230)
font_sub = ImageFont.truetype('/System/Library/Fonts/Supplemental/Futura.ttc', 76)

title_text = "D  U  N  E  S  D  A  Y"
sub_text = "✦   D E C E M B E R   1 8 ,   2 0 2 6   ✦"

t_bbox = draw.textbbox((0, 0), title_text, font=font_title)
s_bbox = draw.textbbox((0, 0), sub_text, font=font_sub)

tw, th = t_bbox[2] - t_bbox[0], t_bbox[3] - t_bbox[1]
sw, sh = s_bbox[2] - s_bbox[0], s_bbox[3] - s_bbox[1]

ty = art_y + new_h + 120
sy = ty + th + 110

# Draw subtle glow for DUNESDAY
for ox, oy in [(-3,0),(3,0),(0,-3),(0,3),(-2,-2),(2,2)]:
    draw.text(((TARGET_W - tw) // 2 + ox, ty + oy), title_text, font=font_title, fill=(16, 185, 129, 90))

# Gold text
draw.text(((TARGET_W - tw) // 2, ty), title_text, font=font_title, fill=(245, 215, 127, 255))
# Emerald date
draw.text(((TARGET_W - sw) // 2, sy), sub_text, font=font_sub, fill=(52, 211, 153, 255))

out_dir = '/Users/ibraheembokhari/.gemini/antigravity/scratch/dunes-day/prints'
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, 'test_01_sovereign_leviathan.png')
canvas.save(out_path, 'PNG', dpi=(350, 350))
print(f"Successfully generated {out_path} at size {canvas.size} with 350 DPI!")
