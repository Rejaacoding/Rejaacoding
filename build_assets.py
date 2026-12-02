import os
import base64
from PIL import Image, ImageDraw, ImageFont, ImageFilter

os.makedirs("assets", exist_ok=True)

# ==========================================
# 1. GENERATE BANNER.PNG (GitHub Dark + Kagari + Font Latin Terbaca)
# ==========================================
W, H = 1200, 460
canvas = Image.new("RGBA", (W, H), "#0D1117")

# Tambah efek subtle glow biru-hijau di belakang teks
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gdraw = ImageDraw.Draw(glow)
gdraw.ellipse((350, 60, 850, 400), fill=(56, 139, 253, 28))
glow = glow.filter(ImageFilter.GaussianBlur(80))
canvas = Image.alpha_composite(canvas, glow)

def paste_character(img_path, align="left"):
    if not os.path.exists(img_path):
        return
    char = Image.open(img_path).convert("RGBA")
    target_h = int(H * 0.96)
    ratio = target_h / char.height
    new_w = int(char.width * ratio)
    char = char.resize((new_w, target_h), Image.Resampling.LANCZOS)
    x = 24 if align == "left" else (W - new_w - 24)
    y = H - target_h
    canvas.paste(char, (x, y), char)

paste_character("assets/kagari-left.png", "left")
paste_character("assets/kagari-right.png", "right")

draw = ImageDraw.Draw(canvas)

# Cari font semi-latin elegan bawaan Windows yang tetap jelas dibaca
font_candidates = [
    ("C:/Windows/Fonts/Gabriola.ttf", 118),
    ("C:/Windows/Fonts/georgiai.ttf", 76),
    ("C:/Windows/Fonts/timesi.ttf", 80),
]
title_font = ImageFont.load_default()
for fpath, fsize in font_candidates:
    if os.path.exists(fpath):
        title_font = ImageFont.truetype(fpath, fsize)
        break

sub_font = (
    ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 18)
    if os.path.exists("C:/Windows/Fonts/consola.ttf")
    else ImageFont.load_default()
)

# Tulis "Reja The Coder" di tengah
title_text = "Reja The Coder"
tb = draw.textbbox((0, 0), title_text, font=title_font)
tw, th = tb[2] - tb[0], tb[3] - tb[1]
tx = (W - tw) / 2
ty = (H - th) / 2 - 28

# Shadow halus + teks putih bersih
draw.text((tx + 2, ty + 3), title_text, fill=(0, 0, 0, 180), font=title_font)
draw.text((tx, ty), title_text, fill="#F0F6FC", font=title_font)

# Subtitle teknis di bawahnya
sub_text = "SOFTWARE ENGINEERING  •  CLOUD INFRASTRUCTURE  •  NETWORK & SYSADMIN"
sb = draw.textbbox((0, 0), sub_text, font=sub_font)
sw = sb[2] - sb[0]
draw.text(((W - sw) / 2, ty + th + 28), sub_text, fill="#8B949E", font=sub_font)

# Border tipis ala GitHub Dark Card
draw.rounded_rectangle([(1, 1), (W - 2, H - 2)], radius=16, outline="#30363D", width=2)
canvas.convert("RGB").save("assets/banner.png", optimize=True)

# ==========================================
# 2. GENERATE STACK.SVG (Sinkron dengan LinkedIn)
# ==========================================
stack_svg = """<svg width="850" height="295" viewBox="0 0 850 295" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="850" height="295" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <circle cx="28" cy="24" r="5.5" fill="#FF5F56"/>
  <circle cx="46" cy="24" r="5.5" fill="#FFBD2E"/>
  <circle cx="64" cy="24" r="5.5" fill="#27C93F"/>
  <line x1="0" y1="44" x2="850" y2="44" stroke="#21262D" stroke-width="1"/>

  <g font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="13">
    <text x="30" y="74" fill="#58A6FF">&gt; cat stack.json</text>

    <text x="30" y="108" fill="#6E7681">networking</text>
    <text x="170" y="108" fill="#C9D1D9">Cisco · MikroTik · Routing &amp; Switching · Dynamic Routing · Redundancy</text>

    <text x="30" y="138" fill="#6E7681">sysadmin</text>
    <text x="170" y="138" fill="#C9D1D9">Linux · DNS · Web &amp; Mail Servers · Apache · MySQL · Proxmox · VMware</text>

    <text x="30" y="168" fill="#6E7681">cloud_infra</text>
    <text x="170" y="168" fill="#C9D1D9">Google Cloud · Kubernetes · Docker · Ansible · AWS · Microsoft Azure</text>

    <text x="30" y="198" fill="#6E7681">software_eng</text>
    <text x="170" y="198" fill="#C9D1D9">Web Apps · TypeScript · React · Python · Bash · Tailwind CSS · Git</text>

    <text x="30" y="228" fill="#6E7681">cybersec</text>
    <text x="170" y="228" fill="#C9D1D9">Nmap · IPTables · Network Scanning · Server Hardening</text>

    <text x="30" y="258" fill="#6E7681">ai_emerging</text>
    <text x="170" y="258" fill="#C9D1D9">Generative AI · Machine Learning · IoT · Agentic AI · Edge AI</text>
    <rect x="665" y="245" width="8" height="16" fill="#10B981">
      <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>"""

with open("assets/stack.svg", "w", encoding="utf-8") as f:
    f.write(stack_svg)

# ==========================================
# 3. GENERATE FEATURED.SVG (Bento Grid SWE + Karakter Kagari)
# ==========================================
kagari_b64_tag = ""
kagari_src = "assets/kagari-right.png" if os.path.exists("assets/kagari-right.png") else "assets/kagari-left.png"
if os.path.exists(kagari_src):
    # Perkecil dulu agar ukuran SVG tetap ringan
    im = Image.open(kagari_src).convert("RGBA")
    im.thumbnail((220, 220), Image.Resampling.LANCZOS)
    im.save("assets/_tmp_kagari.png", optimize=True)
    with open("assets/_tmp_kagari.png", "rb") as img_f:
        b64_str = base64.b64encode(img_f.read()).decode("utf-8")
    os.remove("assets/_tmp_kagari.png")
    kagari_b64_tag = f'<image href="data:image/png;base64,{b64_str}" x="290" y="110" width="165" height="195" opacity="0.28" clip-path="url(#cardClip)" preserveAspectRatio="xMidYMax slice"/>'

featured_svg = f"""<svg width="850" height="335" viewBox="0 0 850 335" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="65" width="435" height="260" rx="14"/>
    </clipPath>
    <linearGradient id="waveGrad" x1="0" y1="0" x2="180" y2="0" gradientUnits="userSpaceOnUse">
      <stop stop-color="#10B981" stop-opacity="0.2"/>
      <stop offset="1" stop-color="#10B981"/>
    </linearGradient>
  </defs>

  <text x="2" y="24" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="22" font-weight="700">Featured Engineering</text>
  <text x="2" y="46" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13">Selected works across fullstack software engineering, cloud infrastructure, and automation.</text>

  <!-- LEFT LARGE CARD -->
  <rect x="0" y="65" width="435" height="260" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  {kagari_b64_tag}
  <path d="M 18 118 Q 55 88, 82 115 T 135 80 T 178 135 T 208 102" stroke="url(#waveGrad)" stroke-width="2.5" fill="none"/>
  <circle cx="208" cy="102" r="3.5" fill="#10B981"/>

  <text x="28" y="114" fill="#8B949E" font-family="ui-monospace, monospace" font-size="11" letter-spacing="1">FULLSTACK &amp; CIVIC PLATFORM</text>
  <text x="28" y="144" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="22" font-weight="700">LaporPAK!</text>
  <text x="28" y="170" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13">End-to-end public reporting web application with</text>
  <text x="28" y="189" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13">custom authentication, geolocation &amp; REST API.</text>

  <g transform="translate(28, 214)" font-family="-apple-system, sans-serif" font-size="11.5" fill="#C9D1D9">
    <rect x="0" y="0" width="84" height="26" rx="8" fill="#161B22" stroke="#30363D"/>
    <text x="42" y="17" text-anchor="middle">TypeScript</text>
    <rect x="94" y="0" width="66" height="26" rx="8" fill="#161B22" stroke="#30363D"/>
    <text x="127" y="17" text-anchor="middle">React</text>
    <rect x="170" y="0" width="76" height="26" rx="8" fill="#161B22" stroke="#30363D"/>
    <text x="208" y="17" text-anchor="middle">Node.js</text>
  </g>

  <circle cx="34" cy="292" r="4" fill="#10B981"/>
  <text x="46" y="296" fill="#10B981" font-family="ui-monospace, monospace" font-size="11" letter-spacing="0.8">SYSTEM ACTIVE · PRODUCTION READY</text>

  <!-- RIGHT TOP CARD -->
  <rect x="453" y="65" width="397" height="122" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <text x="478" y="96" fill="#8B949E" font-family="ui-monospace, monospace" font-size="11" letter-spacing="1">CLOUD-NATIVE AI EDTECH</text>
  <text x="478" y="122" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="19" font-weight="700">HebaTalent</text>
  <text x="478" y="145" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12.5">AI-integrated PBL web platform containerized</text>
  <text x="478" y="163" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12.5">and deployed on Google Cloud Run.</text>
  <rect x="774" y="90" width="8" height="28" rx="2" fill="#30363D"/>
  <rect x="787" y="98" width="8" height="20" rx="2" fill="#10B981"/>
  <rect x="800" y="84" width="8" height="34" rx="2" fill="#30363D"/>
  <rect x="813" y="102" width="8" height="16" rx="2" fill="#3B82F6"/>

  <!-- RIGHT BOTTOM CARD -->
  <rect x="453" y="203" width="397" height="122" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <text x="478" y="234" fill="#8B949E" font-family="ui-monospace, monospace" font-size="11" letter-spacing="1">DEVOPS &amp; AUTOMATION</text>
  <text x="478" y="260" fill="#F0F6FC" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="19" font-weight="700">Workflow-CI-Reza</text>
  <text x="478" y="283" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12.5">Automated CI/CD pipelines, Linux server</text>
  <text x="478" y="301" fill="#8B949E" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="12.5">provisioning, and network infrastructure scripts.</text>
  <polyline points="772,244 795,268 820,252" fill="none" stroke="#484F58" stroke-width="2"/>
  <circle cx="772" cy="244" r="4" fill="#8B949E"/>
  <circle cx="795" cy="268" r="4" fill="#8B949E"/>
  <circle cx="820" cy="252" r="5" fill="#F0F6FC"/>
</svg>"""

with open("assets/featured.svg", "w", encoding="utf-8") as f:
    f.write(featured_svg)

# ==========================================
# 4. GENERATE CONTACT.SVG (GitHub Dark Card)
# ==========================================
contact_svg = """<svg width="420" height="150" viewBox="0 0 420 150" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="420" height="150" rx="12" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <circle cx="24" cy="24" r="4.5" fill="#10B981"/>
  <text x="36" y="28" fill="#F0F6FC" font-family="ui-monospace, monospace" font-size="12" font-weight="700" letter-spacing="1">CONNECT &amp; COLLABORATE</text>
  <line x1="20" y1="42" x2="400" y2="42" stroke="#21262D" stroke-width="1"/>

  <g font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="12">
    <text x="22" y="68" fill="#6E7681">email</text>
    <text x="108" y="68" fill="#C9D1D9">rezaputrairawan1@gmail.com</text>

    <text x="22" y="92" fill="#6E7681">linkedin</text>
    <text x="108" y="92" fill="#58A6FF">in/reza-putra-irawan</text>

    <text x="22" y="116" fill="#6E7681">website</text>
    <text x="108" y="116" fill="#58A6FF">rezaputraporto.vercel.app</text>

    <text x="22" y="138" fill="#6E7681">location</text>
    <text x="108" y="138" fill="#C9D1D9">Sidoarjo, East Java, Indonesia</text>
  </g>
</svg>"""

with open("assets/contact.svg", "w", encoding="utf-8") as f:
    f.write(contact_svg)

print("Sukses! Semua aset (banner.png, stack.svg, featured.svg, contact.svg) selesai dibuat.")
