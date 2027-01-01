#!/usr/bin/env python3
"""Bikin source sintetis 16 detik (testsrc2 + nada) buat contoh render.

Tidak butuh footage siapa pun — aman dijalankan lokal maupun di GitHub Actions.
Output: examples/source-sintetis.mp4 (1280x720, ada audio sine 440Hz berdenyut
supaya loudnorm dan beep bisa diverifikasi).
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "source-sintetis.mp4")

cmd = [
    "ffmpeg", "-y", "-v", "error",
    "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30:duration=16",
    "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=16",
    "-filter_complex",
    "[0:v]drawbox=x=440:y=160:w=400:h=400:color=0x224488@0.85:t=fill,"
    "drawtext=text='SUBJEK':fontsize=64:fontcolor=white:x=(w-text_w)/2:y=320[v];"
    "[1:a]volume='if(between(t,2,3)+between(t,6,7)+between(t,10,11),0.5,0.12)':eval=frame[a]",
    "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
    "-c:a", "aac", "-shortest", OUT,
]
subprocess.run(cmd, check=True)
print(f"OK {OUT}")

# Banner campaign contoh untuk gaya herald (di praktik nyata: banner resmi brief)
from PIL import Image, ImageDraw, ImageFont

banner = Image.new("RGBA", (1600, 360), (12, 12, 40, 255))
d = ImageDraw.Draw(banner)
d.rectangle([0, 0, 1599, 359], outline=(255, 210, 30, 255), width=10)
try:
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 120)
except OSError:
    f = ImageFont.load_default()
d.text((800, 180), "CAMPAIGN BANNER", font=f, fill=(255, 255, 255, 255), anchor="mm")
banner_path = os.path.join(HERE, "banner-contoh.png")
banner.save(banner_path)
print(f"OK {banner_path}")
