import os
from PIL import Image

src_dir = r"c:\Users\qiuyanlong\Desktop\llm"
out_dir = os.path.join(src_dir, "book", "assets", "cropped")
os.makedirs(out_dir, exist_ok=True)

# Tightly tuned crop bounds (right_x, top_frac, bot_frac) to eliminate white right margin,
# dark side pillar strips, top watermark, and bottom subtitles cleanly.
selected = {
    "1.png":  ("fig_layers.png",    628, 0.082, 0.878),
    "2.png":  ("fig_hierarchy.png", 636, 0.082, 0.790),
    "4.png":  ("fig_embed.png",     634, 0.082, 0.775),
    "7.png":  ("fig_prob.png",      638, 0.082, 0.795),
    "9.png":  ("fig_compute.png",   626, 0.082, 0.770),
    "10.png": ("fig_eos.png",       610, 0.082, 0.742),  # Trimmed extra bottom to eliminate white subtitle peek
    "13.png": ("fig_prog_file.png", 626, 0.082, 0.810),
    "15.png": ("fig_emergence.png", 614, 0.082, 0.798),
}

for fname, (out_name, max_right, top_f, bot_f) in selected.items():
    im = Image.open(os.path.join(src_dir, fname)).convert("RGB")
    w, h = im.size
    px = im.load()
    mid_ys = range(int(h * 0.2), int(h * 0.7), 10)
    right_x = min(max_right, w)
    while right_x > 540:
        avg = sum(sum(px[right_x - 1, y]) / 3.0 for y in mid_ys) / len(mid_ys)
        if avg < 180:
            break
        right_x -= 1
    top_y = int(h * top_f)
    bot_y = int(h * bot_f)
    cropped = im.crop((0, top_y, right_x, bot_y))
    out_path = os.path.join(out_dir, out_name)
    cropped.save(out_path, optimize=True)
    print(f"{fname} -> {out_name}: {w}x{h} => {cropped.size[0]}x{cropped.size[1]}")
