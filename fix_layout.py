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

print("kagari-left  :", left_img_path or "TIDAK DITEMUKAN")
print("kagari-right :", right_img_path or "TIDAK DITEMUKAN")

# ==========================================
# 1. BANNER-V3.PNG (Teks Rata Tengah)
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

# Semua baris dipusatkan di tengah (x_off = 0)
lines = [
    ("Reja", 0),
    ("the", 0),
    ("coder", 0),
]
line_gap = 12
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

canvas.convert("RGB").save("assets/banner-v3.png", optimize=True)

# ==========================================
# 2. UPDATE README.MD (Banner v3 + Spotify Compact)
# ==========================================
linkedin_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="#58A6FF"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>'
globe_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'

linkedin_logo = urllib.parse.quote(base64.b64encode(linkedin_svg.encode("utf-8")).decode("utf-8"), safe="")
globe_logo = urllib.parse.quote(base64.b64encode(globe_svg.encode("utf-8")).decode("utf-8"), safe="")

readme = f"""<div align="center">
  <img src="./assets/banner-v3.png" alt="Reja the coder" width="100%" />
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
      <a href="https://spotify-github-profile.kittinanx.com/api/view?uid=31eozqvo4d5y6ng57mv6g4jeitty&redirect=true"><img src="https://spotify-github-profile.kittinanx.com/api/view?uid=31eozqvo4d5y6ng57mv6g4jeitty&cover_image=true&theme=compact&show_offline=true&background_color=0d1117&interchange=false&bar_color=3fb950&bar_color_cover=false" alt="Spotify Status" width="100%" /></a>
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

print("OK: assets/banner-v3.png dan README.md (Spotify compact) siap.")