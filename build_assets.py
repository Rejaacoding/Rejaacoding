import os
import base64
import urllib.parse
from PIL import Image, ImageDraw, ImageFont

os.makedirs("assets", exist_ok=True)

def find_image(candidates):
    for base in candidates:
        if os.path.exists(base):
            return base
        for ext in ("png", "webp", "jpg", "jpeg"):
            p = f"{base}.{ext}"
            if os.path.exists(p):
                return p
    return None

left_img_path = find_image(["assets/kagari-left", "kagari-left"])
right_img_path = find_image(["assets/kagari-right", "kagari-right"])
node_img_path = find_image(["assets/kagarinode.png", "kagarinode.png", "assets/kagarinode", "kagarinode"])

print("kagari-left  :", left_img_path or "TIDAK DITEMUKAN")
print("kagari-right :", right_img_path or "TIDAK DITEMUKAN")
print("kagarinode   :", node_img_path or "TIDAK DITEMUKAN")

# ==========================================
# 1. BANNER-V2.PNG (Format Putih + Serif Tegak Ala Alim + Kagari)
# ==========================================
W, H = 1200, 560
canvas = Image.new("RGBA", (W, H), "#FFFFFF")

def paste_character(img_path, align="left"):
    if not img_path:
        return
    char = Image.open(img_path).convert("RGBA")
    target_h = H
    ratio = target_h / char.height
    new_w = int(char.width * ratio)
    if new_w > 410:
        scale = 410 / new_w
        new_w = 410
        target_h = int(target_h * scale)
    char = char.resize((new_w, target_h), Image.Resampling.LANCZOS)

    # Haluskan tepi dalam agar gambar berlatar putih/terang menyatu ke kanvas
    fade_w = 28
    alpha = char.split()[3]
    px = alpha.load()
    for x in range(fade_w):
        factor = x / float(fade_w)
        col = (new_w - 1 - x) if align == "left" else x
        for y in range(target_h):
            px[col, y] = int(px[col, y] * factor)
    char.putalpha(alpha)

    x_pos = 0 if align == "left" else (W - new_w)
    y_pos = H - target_h
    canvas.paste(char, (x_pos, y_pos), char)

paste_character(left_img_path, "left")
paste_character(right_img_path, "right")

draw = ImageDraw.Draw(canvas)

# Font serif tegak seperti banner Alim
font_candidates = [
    ("C:/Windows/Fonts/times.ttf", 126),
    ("C:/Windows/Fonts/georgia.ttf", 116),
    ("C:/Windows/Fonts/pala.ttf", 120),
]
title_font = ImageFont.load_default()
for fpath, fsize in font_candidates:
    if os.path.exists(fpath):
        title_font = ImageFont.truetype(fpath, fsize)
        break

lines = [
    ("Reja", -24),
    ("the", 36),
    ("coder", -6),
]
line_gap = 10
widths, heights = [], []
for text, _ in lines:
    bb = draw.textbbox((0, 0), text, font=title_font)
    widths.append(bb[2] - bb[0])
    heights.append(bb[3] - bb[1])

total_h = sum(heights) + line_gap * (len(lines) - 1)
curr_y = (H - total_h) / 2 - 22

for i, (text, x_off) in enumerate(lines):
    tx = (W - widths[i]) / 2 + x_off
    draw.text((tx, curr_y), text, fill="#111111", font=title_font)
    # Tambah aksen bintang kecil di atas huruf pertama baris atas seperti Alim
    if i == 0:
        sx = int(tx + widths[i] * 0.56)
        sy = int(curr_y + 12)
        star = [
            (sx, sy - 11), (sx + 3, sy - 3), (sx + 11, sy),
            (sx + 3, sy + 3), (sx, sy + 11), (sx - 3, sy + 3),
            (sx - 11, sy), (sx - 3, sy - 3)
        ]
        draw.polygon(star, fill="#111111")
    curr_y += heights[i] + line_gap

canvas.convert("RGB").save("assets/banner-v2.png", optimize=True)

# ==========================================
# 2. ENGINEERING-V2.SVG (Kredensial LinkedIn + kagarinode.png)
# ==========================================
kagari_panel_img = '<text x="734" y="190" text-anchor="middle" fill="#484F58" font-family="ui-monospace, monospace" font-size="11">kagarinode.png MISSING</text>'
if node_img_path:
    im = Image.open(node_img_path).convert("RGBA")
    im.thumbnail((440, 540), Image.Resampling.LANCZOS)
    im.save("assets/_tmp_kagarinode.png", optimize=True)
    with open("assets/_tmp_kagarinode.png", "rb") as img_f:
        b64_node = base64.b64encode(img_f.read()).decode("utf-8")
    os.remove("assets/_tmp_kagarinode.png")
    kagari_panel_img = f'<image href="data:image/png;base64,{b64_node}" x="634" y="66" width="200" height="246" clip-path="url(#kagariClip)" preserveAspectRatio="xMidYMid slice"/>'

engineering_svg = f"""<svg width="850" height="330" viewBox="0 0 850 330" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="kagariClip">
      <rect x="634" y="66" width="200" height="246" rx="10"/>
    </clipPath>
  </defs>

  <rect width="850" height="330" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>

  <rect width="850" height="48" rx="14" fill="#161B22"/>
  <rect y="34" width="850" height="14" fill="#161B22"/>
  <line x1="0" y1="48" x2="850" y2="48" stroke="#30363D" stroke-width="1"/>

  <text x="22" y="29" fill="#F0F6FC" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="13" font-weight="700" letter-spacing="0.8">VERIFIED ENGINEERING TRACKS</text>
  <rect x="664" y="13" width="168" height="22" rx="11" fill="#0D1117" stroke="#238636"/>
  <circle cx="679" cy="24" r="3.5" fill="#3FB950"/>
  <text x="691" y="28" fill="#3FB950" font-family="ui-monospace, monospace" font-size="10.5" font-weight="600">LINKEDIN VERIFIED</text>

  <!-- Row 01: FULLSTACK -->
  <rect x="18" y="66" width="602" height="74" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="18" y="66" width="4" height="74" rx="2" fill="#3FB950"/>
  <text x="36" y="90" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">TRK-01</text>
  <text x="92" y="90" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">Fullstack &amp; Web Cloud Engineering</text>
  <text x="36" y="112" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.5">Google AI Essentials · Build a Website on Google Cloud · Pemrograman (Micro Skill)</text>
  <text x="36" y="129" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google · Google Cloud · Kominfo (Digital Talent Scholarship)</text>
  <rect x="522" y="79" width="84" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="564" y="94" text-anchor="middle" fill="#3FB950" font-family="ui-monospace, monospace" font-size="10.5">FULLSTACK</text>

  <!-- Row 02: CLOUD RUN (mengikuti DevOps) -->
  <rect x="18" y="152" width="602" height="74" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="18" y="152" width="4" height="74" rx="2" fill="#58A6FF"/>
  <text x="36" y="176" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">TRK-02</text>
  <text x="92" y="176" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">Cloud Run &amp; Cloud Infrastructure</text>
  <text x="36" y="198" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.5">Secure Software Delivery · Cloud Computing AWS · Secure Lakehouse Data</text>
  <text x="36" y="215" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google · Kominfo (DTS) · Google Cloud Developer</text>
  <rect x="522" y="165" width="84" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="564" y="180" text-anchor="middle" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="10.5">CLOUD RUN</text>

  <!-- Row 03: DEVOPS -->
  <rect x="18" y="238" width="602" height="74" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="18" y="238" width="4" height="74" rx="2" fill="#D29922"/>
  <text x="36" y="262" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">TRK-03</text>
  <text x="92" y="262" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">DevOps &amp; Secure Software Delivery</text>
  <text x="36" y="284" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.5">Secure Software Delivery · Cloud Computing AWS · Secure Lakehouse Data</text>
  <text x="36" y="301" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google · Kominfo (DTS) · Google Cloud Developer</text>
  <rect x="522" y="251" width="84" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="564" y="266" text-anchor="middle" fill="#D29922" font-family="ui-monospace, monospace" font-size="10.5">DEVOPS</text>

  <!-- Panel Kanan: kagarinode.png -->
  <rect x="634" y="66" width="200" height="246" rx="10" fill="#0D1117" stroke="#30363D"/>
  {kagari_panel_img}
  <rect x="646" y="282" width="176" height="22" rx="6" fill="#0D1117" stroke="#30363D" fill-opacity="0.88"/>
  <text x="734" y="297" text-anchor="middle" fill="#F0F6FC" font-family="ui-monospace, monospace" font-size="10" letter-spacing="0.8">NODE // KAGARI-01</text>
</svg>"""

with open("assets/engineering-v2.svg", "w", encoding="utf-8") as f:
    f.write(engineering_svg)

# ==========================================
# 3. README.MD (Logo LinkedIn + Bola Dunia Internet + Cache Bust)
# ==========================================
linkedin_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="#58A6FF"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>'
globe_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'

linkedin_logo = urllib.parse.quote(base64.b64encode(linkedin_svg.encode("utf-8")).decode("utf-8"), safe="")
globe_logo = urllib.parse.quote(base64.b64encode(globe_svg.encode("utf-8")).decode("utf-8"), safe="")

readme = f"""<div align="center">
  <img src="./assets/banner-v2.png" alt="Reja the coder" width="100%" />
</div>

### about
Im Software Engineer, Cloud & IT Infrastructure specialist focused on building scalable web applications, Junior Network Engineer, and automated Linux environments. Experienced across Fullstack Web Development, Google Cloud Infrastructure, Network & System Administration, Cybersecurity, and Applied AI / Edge Computing for building, developing, innovative and solutions.

🌐 **[rezaputraporto.vercel.app](https://rezaputraporto.vercel.app/)** &nbsp;•&nbsp; 💼 **[LinkedIn](https://www.linkedin.com/in/reza-putra-irawan/)** &nbsp;•&nbsp; ✉️ **[rezaputrairawan1@gmail.com](mailto:rezaputrairawan1@gmail.com)**

---

### core skills

<p align="left">
  <img src="https://skillicons.dev/icons?i=ts,js,py,bash,react,nextjs,tailwind,vite,nodejs,express,html,css,mysql,postgres,supabase" alt="Software & Fullstack Engineering" />
</p>
<p align="left">
  <img src="https://skillicons.dev/icons?i=linux,debian,ubuntu,docker,kubernetes,ansible,nginx,gcp,aws,azure,git,github,githubactions,vercel,vscode" alt="Cloud, SysAdmin & DevOps" />
</p>

<div align="center">
  <img src="./assets/stack.svg" alt="Tech Stack Terminal" width="100%" />
</div>

<br/>

### Contribution Pacman

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rejaacoding/Rejaacoding/output/pacman-contribution-graph-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Rejaacoding/Rejaacoding/output/pacman-contribution-graph.svg" />
  <img alt="pacman contribution graph" src="https://raw.githubusercontent.com/Rejaacoding/Rejaacoding/output/pacman-contribution-graph-dark.svg" width="100%" />
</picture>

<br/>

<div align="center">
  <img src="./assets/engineering-v2.svg" alt="Verified Engineering Tracks" width="100%" />
</div>

<br/>

<table>
  <tr>
    <td width="50%" align="center" valign="middle">
      <a href="https://spotify-github-profile.kittinanx.com/api/view?uid=31eozqvo4d5y6ng57mv6g4jeitty&redirect=true"><img src="https://spotify-github-profile.kittinanx.com/api/view?uid=31eozqvo4d5y6ng57mv6g4jeitty&cover_image=true&theme=default&show_offline=true&background_color=0d1117&interchange=false&bar_color=3fb950&bar_color_cover=false" alt="Spotify Status" width="100%" /></a>
    </td>
    <td width="50%" align="center" valign="middle">
      <img src="./assets/contact.svg" alt="Direct Channels" width="100%" />
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://www.linkedin.com/in/reza-putra-irawan/"><img src="https://img.shields.io/badge/LinkedIn-0D1117?style=for-the-badge&logo=data:image/svg+xml;base64,{linkedin_logo}" alt="LinkedIn" /></a>&nbsp;<a href="mailto:rezaputrairawan1@gmail.com"><img src="https://img.shields.io/badge/Email-0D1117?style=for-the-badge&logo=gmail&logoColor=EA4335" alt="Email" /></a>&nbsp;<a href="https://rezaputraporto.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-0D1117?style=for-the-badge&logo=data:image/svg+xml;base64,{globe_logo}" alt="Portfolio" /></a>&nbsp;<a href="https://instagram.com/rejaamrn"><img src="https://img.shields.io/badge/Instagram-0D1117?style=for-the-badge&logo=instagram&logoColor=E4405F" alt="Instagram" /></a>
</p>
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme)

print("OK: assets/banner-v2.png, assets/engineering-v2.svg, dan README.md berhasil dibuat.")