import os
import glob
import base64
from PIL import Image, ImageDraw, ImageFont, ImageFilter

os.makedirs("assets", exist_ok=True)

def find_image(base_name):
    for ext in ("png", "webp", "jpg", "jpeg"):
        path = f"assets/{base_name}.{ext}"
        if os.path.exists(path):
            return path
    return None

left_img_path = find_image("kagari-left")
right_img_path = find_image("kagari-right")

if not left_img_path:
    print("[PERINGATAN] File assets/kagari-left.(png/jpg/webp) tidak ditemukan!")
if not right_img_path:
    print("[PERINGATAN] File assets/kagari-right.(png/jpg/webp) tidak ditemukan!")

# ==========================================
# 1. BANNER.PNG (Dark GitHub + Kagari + Teks 3 Baris)
# ==========================================
W, H = 1200, 500
canvas = Image.new("RGBA", (W, H), "#0D1117")

# Glow halus di tengah belakang teks
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gdraw = ImageDraw.Draw(glow)
gdraw.ellipse((380, 60, 820, 440), fill=(56, 139, 253, 24))
glow = glow.filter(ImageFilter.GaussianBlur(75))
canvas = Image.alpha_composite(canvas, glow)

def paste_character(img_path, align="left"):
    if not img_path:
        return
    char = Image.open(img_path).convert("RGBA")
    target_h = int(H * 0.94)
    ratio = target_h / char.height
    new_w = int(char.width * ratio)
    if new_w > 390:
        scale = 390 / new_w
        new_w = 390
        target_h = int(target_h * scale)
    char = char.resize((new_w, target_h), Image.Resampling.LANCZOS)
    x = 24 if align == "left" else (W - new_w - 24)
    y = H - target_h
    canvas.paste(char, (x, y), char)

paste_character(left_img_path, "left")
paste_character(right_img_path, "right")

draw = ImageDraw.Draw(canvas)

# Font semi-latin yang tetap jelas dibaca
font_candidates = [
    ("C:/Windows/Fonts/georgiai.ttf", 92),
    ("C:/Windows/Fonts/timesi.ttf", 96),
    ("C:/Windows/Fonts/Gabriola.ttf", 118),
]
title_font = ImageFont.load_default()
for fpath, fsize in font_candidates:
    if os.path.exists(fpath):
        title_font = ImageFont.truetype(fpath, fsize)
        break

lines = ["Reja", "The", "Coder"]
line_heights = []
line_widths = []
for line in lines:
    bbox = draw.textbbox((0, 0), line, font=title_font)
    line_widths.append(bbox[2] - bbox[0])
    line_heights.append(bbox[3] - bbox[1])

spacing = 18
total_h = sum(line_heights) + spacing * (len(lines) - 1)
current_y = (H - total_h) / 2 - 10

for i, line in enumerate(lines):
    tx = (W - line_widths[i]) / 2
    draw.text((tx + 2, current_y + 3), line, fill=(0, 0, 0, 190), font=title_font)
    draw.text((tx, current_y), line, fill="#F0F6FC", font=title_font)
    current_y += line_heights[i] + spacing

draw.rounded_rectangle([(1, 1), (W - 2, H - 2)], radius=16, outline="#30363D", width=2)
canvas.convert("RGB").save("assets/banner.png", optimize=True)

# ==========================================
# 2. ENGINEERING.SVG (Desain Baru: Service Registry + Panel Kagari)
# ==========================================
kagari_panel_img = ""
kagari_src = right_img_path or left_img_path
if kagari_src:
    im = Image.open(kagari_src).convert("RGBA")
    im.thumbnail((240, 260), Image.Resampling.LANCZOS)
    im.save("assets/_tmp_kagari.png", optimize=True)
    with open("assets/_tmp_kagari.png", "rb") as img_f:
        b64_str = base64.b64encode(img_f.read()).decode("utf-8")
    os.remove("assets/_tmp_kagari.png")
    kagari_panel_img = f'<image href="data:image/png;base64,{b64_str}" x="640" y="76" width="190" height="236" clip-path="url(#kagariClip)" preserveAspectRatio="xMidYMax meet"/>'
else:
    kagari_panel_img = '<text x="735" y="195" text-anchor="middle" fill="#484F58" font-family="ui-monospace, monospace" font-size="11">NO IMAGE FOUND</text>'

engineering_svg = f"""<svg width="850" height="330" viewBox="0 0 850 330" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="kagariClip">
      <rect x="636" y="72" width="198" height="242" rx="10"/>
    </clipPath>
    <pattern id="dotGrid" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#21262D"/>
    </pattern>
  </defs>

  <!-- Outer Shell -->
  <rect width="850" height="330" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>

  <!-- Top Console Header -->
  <rect width="850" height="48" rx="14" fill="#161B22"/>
  <rect y="34" width="850" height="14" fill="#161B22"/>
  <line x1="0" y1="48" x2="850" y2="48" stroke="#30363D" stroke-width="1"/>

  <text x="22" y="29" fill="#F0F6FC" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="13" font-weight="700" letter-spacing="0.8">PRODUCTION SERVICE REGISTRY</text>
  <rect x="688" y="13" width="142" height="22" rx="11" fill="#0D1117" stroke="#238636"/>
  <circle cx="702" cy="24" r="3.5" fill="#3FB950"/>
  <text x="713" y="28" fill="#3FB950" font-family="ui-monospace, monospace" font-size="10.5" font-weight="600">3 SERVICES ONLINE</text>

  <!-- Service Row 01 -->
  <rect x="18" y="66" width="602" height="74" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="18" y="66" width="4" height="74" rx="2" fill="#3FB950"/>
  <text x="36" y="90" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">SVC-01</text>
  <text x="92" y="90" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">LaporPAK!</text>
  <text x="36" y="112" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12">Fullstack civic reporting platform with auth, geolocation &amp; REST API.</text>
  <text x="36" y="129" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">TypeScript · React · Node.js · Supabase</text>
  <rect x="526" y="79" width="80" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="566" y="94" text-anchor="middle" fill="#3FB950" font-family="ui-monospace, monospace" font-size="10.5">FULLSTACK</text>

  <!-- Service Row 02 -->
  <rect x="18" y="152" width="602" height="74" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="18" y="152" width="4" height="74" rx="2" fill="#58A6FF"/>
  <text x="36" y="176" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">SVC-02</text>
  <text x="92" y="176" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">HebaTalent</text>
  <text x="36" y="198" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12">AI-integrated Project-Based Learning web app deployed on Google Cloud Run.</text>
  <text x="36" y="215" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google Cloud · Docker · Applied AI · Web App</text>
  <rect x="526" y="165" width="80" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="566" y="180" text-anchor="middle" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="10.5">CLOUD RUN</text>

  <!-- Service Row 03 -->
  <rect x="18" y="238" width="602" height="74" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="18" y="238" width="4" height="74" rx="2" fill="#D29922"/>
  <text x="36" y="262" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">SVC-03</text>
  <text x="92" y="262" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">Workflow-CI-Reza</text>
  <text x="36" y="284" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12">Automated CI/CD pipelines, Linux server provisioning &amp; network automation.</text>
  <text x="36" y="301" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Linux · Ansible · GitHub Actions · Bash · Python</text>
  <rect x="526" y="251" width="80" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="566" y="266" text-anchor="middle" fill="#D29922" font-family="ui-monospace, monospace" font-size="10.5">DEVOPS</text>

  <!-- Right Dedicated Operator Panel (Fuyukawa Kagari) -->
  <rect x="634" y="66" width="200" height="246" rx="10" fill="#0D1117" stroke="#30363D"/>
  <rect x="634" y="66" width="200" height="246" rx="10" fill="url(#dotGrid)"/>
  {kagari_panel_img}
  <rect x="646" y="282" width="176" height="22" rx="6" fill="#161B22" stroke="#30363D" fill-opacity="0.92"/>
  <text x="734" y="297" text-anchor="middle" fill="#C9D1D9" font-family="ui-monospace, monospace" font-size="10" letter-spacing="0.8">NODE // KAGARI-01</text>
</svg>"""

with open("assets/engineering.svg", "w", encoding="utf-8") as f:
    f.write(engineering_svg)

# ==========================================
# 3. CONTACT.SVG (Seimbang Tingginya dengan Spotify Card)
# ==========================================
contact_svg = """<svg width="420" height="190" viewBox="0 0 420 190" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="420" height="190" rx="12" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <rect width="420" height="40" rx="12" fill="#161B22"/>
  <rect y="28" width="420" height="12" fill="#161B22"/>
  <line x1="0" y1="40" x2="420" y2="40" stroke="#30363D" stroke-width="1"/>

  <circle cx="22" cy="20" r="4.5" fill="#3FB950"/>
  <text x="35" y="24" fill="#F0F6FC" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" letter-spacing="1">DIRECT CHANNELS</text>

  <g font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="12">
    <text x="22" y="72" fill="#6E7681">email</text>
    <text x="112" y="72" fill="#C9D1D9">rezaputrairawan1@gmail.com</text>

    <text x="22" y="102" fill="#6E7681">linkedin</text>
    <text x="112" y="102" fill="#58A6FF">in/reza-putra-irawan</text>

    <text x="22" y="132" fill="#6E7681">portfolio</text>
    <text x="112" y="132" fill="#58A6FF">rezaputraporto.vercel.app</text>

    <text x="22" y="162" fill="#6E7681">location</text>
    <text x="112" y="162" fill="#C9D1D9">Sidoarjo, East Java, Indonesia</text>
  </g>
</svg>"""

with open("assets/contact.svg", "w", encoding="utf-8") as f:
    f.write(contact_svg)

print("Selesai membuat banner.png, engineering.svg, dan contact.svg.")
