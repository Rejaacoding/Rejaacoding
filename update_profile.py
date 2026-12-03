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
anime_prog_path = find_image(["assets/animeprogramming.png", "animeprogramming.png", "assets/animeprogramming", "animeprogramming"])
yt_cover_path = find_image(["assets/ytcover.png", "ytcover.png", "assets/ytcover", "ytcover"])

print("kagari-left      :", left_img_path or "TIDAK DITEMUKAN")
print("kagari-right     :", right_img_path or "TIDAK DITEMUKAN")
print("animeprogramming :", anime_prog_path or "TIDAK DITEMUKAN")
print("ytcover (opsional):", yt_cover_path or "Pakai ikon YouTube Music default")

# ==========================================
# 1. BANNER-V4.PNG (Tanpa Edge Fade + Role Serif Kecil)
# ==========================================
W, H = 1200, 580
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
    x_pos = 0 if align == "left" else (W - new_w)
    y_pos = H - target_h
    canvas.paste(char, (x_pos, y_pos), char)

paste_character(left_img_path, "left")
paste_character(right_img_path, "right")

draw = ImageDraw.Draw(canvas)

font_path = None
for candidate in ("C:/Windows/Fonts/times.ttf", "C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/pala.ttf"):
    if os.path.exists(candidate):
        font_path = candidate
        break

title_font = ImageFont.truetype(font_path, 114) if font_path else ImageFont.load_default()
role_font = ImageFont.truetype(font_path, 25) if font_path else ImageFont.load_default()

items = [
    ("Reja", title_font, "#111111", 16),
    ("the", title_font, "#111111", 16),
    ("coder", title_font, "#111111", 30),
    ("Software Engineer", role_font, "#222222", 10),
    ("System Administrator", role_font, "#222222", 0),
]

metrics = []
total_h = 0
for text, fnt, color, gap in items:
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw = bb[2] - bb[0]
    th = bb[3] - bb[1]
    metrics.append((text, fnt, color, gap, bb, tw, th))
    total_h += th + gap

curr_y = (H - total_h) / 2 - 4

for idx, (text, fnt, color, gap, bb, tw, th) in enumerate(metrics):
    tx = (W - tw) / 2 - bb[0]
    ty = curr_y - bb[1]
    draw.text((tx, ty), text, fill=color, font=fnt)

    if idx == 0:
        sx = int((W - tw) / 2 + tw * 0.56)
        sy = int(curr_y - 10)
        star = [
            (sx, sy - 10), (sx + 3, sy - 3), (sx + 10, sy),
            (sx + 3, sy + 3), (sx, sy + 10), (sx - 3, sy + 3),
            (sx - 10, sy), (sx - 3, sy - 3)
        ]
        draw.polygon(star, fill="#111111")

    curr_y += th + gap

canvas.convert("RGB").save("assets/banner-v4.png", optimize=True)

# ==========================================
# 2. ENGINEERING-V3.SVG (Widescreen Pure Image + 3 Tracks Penuh)
# ==========================================
prog_img_tag = '<text x="638" y="135" text-anchor="middle" fill="#484F58" font-family="ui-monospace, monospace" font-size="11">animeprogramming.png MISSING</text>'
if anime_prog_path:
    im = Image.open(anime_prog_path).convert("RGB")
    im.thumbnail((768, 448), Image.Resampling.LANCZOS)
    im.save("assets/_tmp_prog.jpg", quality=88, optimize=True)
    with open("assets/_tmp_prog.jpg", "rb") as img_f:
        b64_prog = base64.b64encode(img_f.read()).decode("utf-8")
    os.remove("assets/_tmp_prog.jpg")
    prog_img_tag = f'<image href="data:image/jpeg;base64,{b64_prog}" x="446" y="20" width="384" height="224" clip-path="url(#progClip)" preserveAspectRatio="xMidYMid slice"/>'

engineering_svg = f"""<svg width="850" height="522" viewBox="0 0 850 522" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="progClip">
      <rect x="446" y="20" width="384" height="224" rx="10"/>
    </clipPath>
  </defs>

  <rect width="850" height="522" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>

  <!-- Top Left: Header Bersih Tanpa Badge LinkedIn Verified -->
  <rect x="26" y="72" width="36" height="3.5" rx="2" fill="#58A6FF"/>
  <text x="26" y="114" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="27" font-weight="700" letter-spacing="-0.4">Verified Engineering</text>
  <text x="26" y="148" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="27" font-weight="700" letter-spacing="-0.4">Tracks</text>
  <text x="26" y="182" fill="#8B949E" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="11.5" letter-spacing="0.8">FULLSTACK · CLOUD RUN · DEVOPS</text>

  <!-- Top Right: Pure Landscape Image (animeprogramming.png, tanpa judul/kotak tambahan) -->
  {prog_img_tag}

  <line x1="20" y1="262" x2="830" y2="262" stroke="#21262D" stroke-width="1"/>

  <!-- Row 01: FULLSTACK -->
  <rect x="20" y="278" width="810" height="68" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="20" y="278" width="4" height="68" rx="2" fill="#3FB950"/>
  <text x="38" y="301" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">TRK-01</text>
  <text x="94" y="301" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">Fullstack &amp; Web Cloud Engineering</text>
  <text x="38" y="321" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12">Google AI Essentials · Build a Website on Google Cloud · Pemrograman (Micro Skill)</text>
  <text x="38" y="337" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google · Google Cloud · Kominfo (Digital Talent Scholarship)</text>
  <rect x="726" y="290" width="88" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="770" y="305" text-anchor="middle" fill="#3FB950" font-family="ui-monospace, monospace" font-size="10.5">FULLSTACK</text>

  <!-- Row 02: CLOUD RUN -->
  <rect x="20" y="358" width="810" height="68" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="20" y="358" width="4" height="68" rx="2" fill="#58A6FF"/>
  <text x="38" y="381" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">TRK-02</text>
  <text x="94" y="381" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">Cloud Run &amp; Cloud Infrastructure</text>
  <text x="38" y="401" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12">Secure Software Delivery · Cloud Computing AWS · Secure Lakehouse Data</text>
  <text x="38" y="417" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google · Kominfo (DTS) · Google Cloud Developer</text>
  <rect x="726" y="370" width="88" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="770" y="385" text-anchor="middle" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="10.5">CLOUD RUN</text>

  <!-- Row 03: DEVOPS -->
  <rect x="20" y="438" width="810" height="68" rx="10" fill="#161B22" stroke="#21262D"/>
  <rect x="20" y="438" width="4" height="68" rx="2" fill="#D29922"/>
  <text x="38" y="461" fill="#58A6FF" font-family="ui-monospace, monospace" font-size="11">TRK-03</text>
  <text x="94" y="461" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15.5" font-weight="700">DevOps &amp; Secure Software Delivery</text>
  <text x="38" y="481" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12">Secure Software Delivery · Cloud Computing AWS · Secure Lakehouse Data</text>
  <text x="38" y="497" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">Google · Kominfo (DTS) · Google Cloud Developer</text>
  <rect x="726" y="450" width="88" height="22" rx="6" fill="#0D1117" stroke="#30363D"/>
  <text x="770" y="465" text-anchor="middle" fill="#D29922" font-family="ui-monospace, monospace" font-size="10.5">DEVOPS</text>
</svg>"""

with open("assets/engineering-v3.svg", "w", encoding="utf-8") as f:
    f.write(engineering_svg)

# ==========================================
# 3. YTMUSIC.SVG (Compact 420x190, Cover Kecil 96x96)
# ==========================================
if yt_cover_path:
    cim = Image.open(yt_cover_path).convert("RGB")
    cim.thumbnail((192, 192), Image.Resampling.LANCZOS)
    cim.save("assets/_tmp_ytcover.jpg", quality=88, optimize=True)
    with open("assets/_tmp_ytcover.jpg", "rb") as cf:
        b64_cover = base64.b64encode(cf.read()).decode("utf-8")
    os.remove("assets/_tmp_ytcover.jpg")
    cover_block = f'<image href="data:image/jpeg;base64,{b64_cover}" x="22" y="64" width="96" height="96" clip-path="url(#coverClip)" preserveAspectRatio="xMidYMid slice"/>'
else:
    cover_block = """
    <rect x="22" y="64" width="96" height="96" rx="10" fill="#161B22" stroke="#30363D"/>
    <circle cx="70" cy="112" r="28" fill="#FF0033"/>
    <circle cx="70" cy="112" r="21" fill="none" stroke="#FFFFFF" stroke-width="2.2"/>
    <polygon points="64,102 64,122 81,112" fill="#FFFFFF"/>
    """

ytmusic_svg = f"""<svg width="420" height="190" viewBox="0 0 420 190" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="coverClip">
      <rect x="22" y="64" width="96" height="96" rx="10"/>
    </clipPath>
  </defs>

  <rect width="420" height="190" rx="12" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <rect width="420" height="40" rx="12" fill="#161B22"/>
  <rect y="28" width="420" height="12" fill="#161B22"/>
  <line x1="0" y1="40" x2="420" y2="40" stroke="#30363D" stroke-width="1"/>

  <circle cx="22" cy="20" r="5" fill="#FF0033"/>
  <text x="35" y="24" fill="#F0F6FC" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" letter-spacing="1">YOUTUBE MUSIC</text>

  {cover_block}

  <text x="136" y="88" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="16" font-weight="700">Coding &amp; Focus Mix</text>
  <text x="136" y="110" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12.5">Listening on YouTube Music</text>
  <text x="136" y="130" fill="#6E7681" font-family="ui-monospace, monospace" font-size="10.5">music.youtube.com</text>

  <!-- Subtle Animated Equalizer -->
  <g fill="#FF0033">
    <rect x="136" y="146" width="4" height="12" rx="2"><animate attributeName="height" values="6;14;6" dur="0.9s" repeatCount="indefinite"/><animate attributeName="y" values="152;144;152" dur="0.9s" repeatCount="indefinite"/></rect>
    <rect x="144" y="142" width="4" height="16" rx="2"><animate attributeName="height" values="14;6;14" dur="0.7s" repeatCount="indefinite"/><animate attributeName="y" values="144;152;144" dur="0.7s" repeatCount="indefinite"/></rect>
    <rect x="152" y="148" width="4" height="10" rx="2"><animate attributeName="height" values="8;16;8" dur="1.1s" repeatCount="indefinite"/><animate attributeName="y" values="150;142;150" dur="1.1s" repeatCount="indefinite"/></rect>
    <rect x="160" y="144" width="4" height="14" rx="2"><animate attributeName="height" values="12;5;12" dur="0.8s" repeatCount="indefinite"/><animate attributeName="y" values="146;153;146" dur="0.8s" repeatCount="indefinite"/></rect>
  </g>
</svg>"""

with open("assets/ytmusic.svg", "w", encoding="utf-8") as f:
    f.write(ytmusic_svg)

# ==========================================
# 4. UPDATE README.MD
# ==========================================
linkedin_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="#58A6FF"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>'
globe_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'

linkedin_logo = urllib.parse.quote(base64.b64encode(linkedin_svg.encode("utf-8")).decode("utf-8"), safe="")
globe_logo = urllib.parse.quote(base64.b64encode(globe_svg.encode("utf-8")).decode("utf-8"), safe="")

readme = f"""<div align="center">
  <img src="./assets/banner-v4.png" alt="Reja the coder" width="100%" />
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
  <img src="./assets/engineering-v3.svg" alt="Verified Engineering Tracks" width="100%" />
</div>

<br/>

<table>
  <tr>
    <td width="50%" align="center" valign="middle">
      <a href="https://music.youtube.com/"><img src="./assets/ytmusic.svg" alt="YouTube Music" width="100%" /></a>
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

print("OK: banner-v4.png, engineering-v3.svg, ytmusic.svg, dan README.md selesai dibuat.")