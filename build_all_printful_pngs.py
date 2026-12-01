import os, cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

brain_dir = '/Users/ibraheembokhari/.gemini/antigravity/brain/f0da6a70-0f3d-4c10-8d53-629ed5a5b2ee'
out_dir = '/Users/ibraheembokhari/.gemini/antigravity/scratch/dunes-day/prints'
preview_dir = os.path.join(out_dir, 'previews')
os.makedirs(out_dir, exist_ok=True)
os.makedirs(preview_dir, exist_ok=True)

TARGET_W, TARGET_H = 4200, 5600

font_title_path = '/System/Library/Fonts/Supplemental/Didot.ttc'
font_sub_path = '/System/Library/Fonts/Supplemental/Futura.ttc'

def extract_clean_alpha(img_rgb, is_circular=False, threshold=24):
    arr = np.array(img_rgb)
    h, w = arr.shape[:2]
    max_c = np.max(arr, axis=2)
    
    # Exterior connected dark region from image edges
    dark = (max_c < threshold).astype(np.uint8)
    num_labels, labels = cv2.connectedComponents(dark)
    perimeter = np.concatenate([labels[0, :], labels[-1, :], labels[:, 0], labels[:, -1]])
    border_labels = set(np.unique(perimeter))
    
    exterior = np.zeros((h, w), dtype=np.uint8)
    for lbl in border_labels:
        if lbl != 0:
            exterior[labels == lbl] = 255
            
    # Alpha mask: foreground = 255, exterior = 0
    alpha = (255 - exterior).astype(np.float32)
    # Anti-alias transition (3x3 gaussian)
    alpha = cv2.GaussianBlur(alpha, (5, 5), 0)
    
    # Preserve star motes / spice sparks on the exterior
    glow_alpha = np.clip((max_c.astype(np.float32) - 14) * 3.8, 0, 255)
    final_alpha = np.where(exterior > 0, np.maximum(alpha, glow_alpha), 255.0)
    final_alpha = np.clip(final_alpha, 0, 255).astype(np.uint8)
    
    rgba = np.dstack([arr, final_alpha])
    return Image.fromarray(rgba, 'RGBA')

designs = [
    {
        'id': '01',
        'slug': 'dunesday_01_sovereign_leviathan',
        'title': 'Sovereign of the Sands',
        'file': 'dunesday_sovereign_leviathan_1796008052246.jpg',
        'style': 'framed',
        'art_max_w': 3800,
        'art_max_h': 4300,
        'art_y': 180,
        'has_internal_text': False
    },
    {
        'id': '02',
        'slug': 'dunesday_02_twin_suns_eclipse',
        'title': 'Twin Suns Incursion Eclipse',
        'file': 'dunesday_twin_suns_1796008067924.jpg',
        'style': 'framed',
        'art_max_w': 3800,
        'art_max_h': 4300,
        'art_y': 180,
        'has_internal_text': False
    },
    {
        'id': '03',
        'slug': 'dunesday_03_sacred_blades',
        'title': 'The Sacred Blades (Crysknife & Scepter)',
        'file': 'dunesday_crysknife_scepter_1796008084994.jpg',
        'style': 'emblem',
        'art_max_w': 3700,
        'art_max_h': 4300,
        'art_y': 160,
        'has_internal_text': False
    },
    {
        'id': '04',
        'slug': 'dunesday_04_sandworm_incursion',
        'title': 'The Sandworm Incursion',
        'file': 'dunesday_sandworm_incursion_1796008099955.jpg',
        'style': 'framed',
        'art_max_w': 3800,
        'art_max_h': 4300,
        'art_y': 180,
        'has_internal_text': True,
        'plaque_rect': [210, 960, 685, 1105] # Clear out DUNE and put DUNESDAY inside
    },
    {
        'id': '05',
        'slug': 'dunesday_05_sovereign_prophet',
        'title': 'The Sovereign Prophet',
        'file': 'dunesday_sovereign_icon_1796008165194.jpg',
        'style': 'framed',
        'art_max_w': 3800,
        'art_max_h': 4300,
        'art_y': 180,
        'has_internal_text': False
    },
    {
        'id': '06',
        'slug': 'dunesday_06_throne_across_worlds',
        'title': 'The Throne Across Worlds',
        'file': 'dunesday_throne_sands_1796008151670.jpg',
        'style': 'framed',
        'art_max_w': 3800,
        'art_max_h': 4300,
        'art_y': 180,
        'has_internal_text': False
    },
    {
        'id': '07',
        'slug': 'dunesday_07_imperial_crest',
        'title': 'Imperial Incursion Crest',
        'file': 'dunesday_imperial_crest_1796008181800.jpg',
        'style': 'emblem',
        'art_max_w': 3700,
        'art_max_h': 4300,
        'art_y': 160,
        'has_internal_text': False
    },
    {
        'id': '08',
        'slug': 'dunesday_08_cosmic_convergence',
        'title': 'Two Worlds Collide (Cosmic Convergence)',
        'file': 'dunesday_cosmic_convergence_1796008199488.jpg',
        'style': 'emblem',
        'art_max_w': 3700,
        'art_max_h': 4300,
        'art_y': 160,
        'has_internal_text': False
    }
]

print("Starting generation of 8 Printful master 350 DPI PNGs...")

font_title = ImageFont.truetype(font_title_path, 230)
font_sub = ImageFont.truetype(font_sub_path, 74)

for d in designs:
    src_path = os.path.join(brain_dir, d['file'])
    raw_img = Image.open(src_path).convert('RGB')
    
    # Handle internal text cleanup if needed
    if d.get('has_internal_text') and 'plaque_rect' in d:
        p = d['plaque_rect']
        draw_raw = ImageDraw.Draw(raw_img)
        draw_raw.rectangle(p, fill=(0, 0, 0))
        # Add internal plaque typography
        f_plaque_title = ImageFont.truetype(font_title_path, 52)
        f_plaque_date = ImageFont.truetype(font_sub_path, 22)
        
        tw = draw_raw.textbbox((0,0), "DUNESDAY", font=f_plaque_title)
        dw = draw_raw.textbbox((0,0), "12 • 18 • 2026", font=f_plaque_date)
        
        draw_raw.text(((raw_img.width - (tw[2]-tw[0]))//2, 985), "DUNESDAY", font=f_plaque_title, fill=(245, 215, 127))
        draw_raw.text(((raw_img.width - (dw[2]-dw[0]))//2, 1055), "12 • 18 • 2026", font=f_plaque_date, fill=(52, 211, 153))

    # Extract transparent background
    rgba = extract_clean_alpha(raw_img, is_circular=(d['style'] == 'emblem'))
    
    # Create 4200 x 5600 Printful Canvas
    canvas = Image.new('RGBA', (TARGET_W, TARGET_H), (0, 0, 0, 0))
    
    # Scale artwork
    aw, ah = rgba.size
    scale = min(d['art_max_w'] / aw, d['art_max_h'] / ah)
    nw, nh = int(aw * scale), int(ah * scale)
    scaled_art = rgba.resize((nw, nh), Image.Resampling.LANCZOS)
    scaled_art = scaled_art.filter(ImageFilter.UnsharpMask(radius=1.5, percent=125, threshold=3))
    
    art_x = (TARGET_W - nw) // 2
    art_y = d['art_y']
    canvas.paste(scaled_art, (art_x, art_y), scaled_art)
    
    # Render typography below the artwork (for all designs)
    draw = ImageDraw.Draw(canvas)
    title_text = "D  U  N  E  S  D  A  Y"
    sub_text = "•   D E C E M B E R   1 8 ,   2 0 2 6   •"
    
    t_bbox = draw.textbbox((0, 0), title_text, font=font_title)
    s_bbox = draw.textbbox((0, 0), sub_text, font=font_sub)
    
    tw = t_bbox[2] - t_bbox[0]
    th = t_bbox[3] - t_bbox[1]
    sw = s_bbox[2] - s_bbox[0]
    sh = s_bbox[3] - s_bbox[1]
    
    ty = art_y + nh + 120
    sy = ty + th + 105
    
    # Gold & Emerald Typography
    for ox, oy in [(-3,0),(3,0),(0,-3),(0,3),(-2,-2),(2,2)]:
        draw.text(((TARGET_W - tw) // 2 + ox, ty + oy), title_text, font=font_title, fill=(16, 185, 129, 90))
    draw.text(((TARGET_W - tw) // 2, ty), title_text, font=font_title, fill=(245, 215, 127, 255))
    draw.text(((TARGET_W - sw) // 2, sy), sub_text, font=font_sub, fill=(52, 211, 153, 255))
    
    # Save High-Res Master PNG (350 DPI)
    out_file = os.path.join(out_dir, f"{d['slug']}.png")
    canvas.save(out_file, 'PNG', dpi=(350, 350))
    
    # Also save a crisp thumbnail preview for review
    preview_thumb = canvas.resize((750, 1000), Image.Resampling.LANCZOS)
    # Composite over dark slate fabric color (HEX #12151B)
    fabric_bg = Image.new('RGBA', preview_thumb.size, (18, 21, 27, 255))
    comp = Image.alpha_composite(fabric_bg, preview_thumb).convert('RGB')
    preview_file = os.path.join(preview_dir, f"{d['slug']}_preview.jpg")
    comp.save(preview_file, 'JPEG', quality=95)
    
    # Also copy preview to brain directory so it can be viewed directly
    brain_preview = os.path.join(brain_dir, f"{d['slug']}_preview.jpg")
    comp.save(brain_preview, 'JPEG', quality=95)
    
    file_mb = os.path.getsize(out_file) / (1024 * 1024)
    print(f"[{d['id']}/08] Generated: {d['slug']}.png ({file_mb:.2f} MB, 4200x5600 @ 350 DPI)")

print("All 8 Master Printful Graphics successfully created!")
