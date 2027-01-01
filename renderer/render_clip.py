#!/usr/bin/env python3
"""Renderer klip vertikal 1080x1920 — gaya hook-typography / core-edit / herald.

Satu file job JSON masuk, satu MP4 keluar. Overlay teks digambar dengan Pillow
(hook 2 baris, subtitle tipografi, pill sponsor, watermark handle, lyric,
banner campaign), video dipotong + di-crop + audio di-beep/loudnorm dengan ffmpeg.

Contoh:
    python3 renderer/render_clip.py examples/job-hook-typography.json

Skema job: lihat examples/*.json dan README.md.
Butuh: ffmpeg, ffprobe, Pillow. Font dicari otomatis (Noto Sans Display /
DejaVu / Liberation); di GitHub Actions ubuntu-latest ketiganya tersedia
setelah `apt-get install -y fonts-noto-core fonts-dejavu-core`.
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
RED = (255, 30, 30)
WHITE = (255, 255, 255)

FONT_CANDIDATES = {
    "black": ["NotoSansDisplay-Black.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"],
    "black_italic": ["NotoSansDisplay-BlackItalic.ttf", "NotoSansDisplay-ExtraBoldItalic.ttf",
                     "LiberationSans-BoldItalic.ttf", "DejaVuSans-Bold.ttf"],
    "bold": ["NotoSansDisplay-Bold.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"],
    "serif_italic": ["LiberationSerif-BoldItalic.ttf", "DejaVuSerif-Bold.ttf"],
}
FONT_DIRS = ["/usr/share/fonts/truetype/noto", "/usr/share/fonts/truetype/dejavu",
             "/usr/share/fonts/truetype/liberation", "/usr/share/fonts"]


def font_path(kind):
    for name in FONT_CANDIDATES[kind]:
        for d in FONT_DIRS:
            p = os.path.join(d, name)
            if os.path.exists(p):
                return p
    raise SystemExit(f"font {kind} tidak ditemukan; install fonts-noto-core / fonts-dejavu-core")


def font(kind, size):
    return ImageFont.truetype(font_path(kind), size)


def text_w(draw, s, f, stroke=0, tracking=0):
    box = draw.textbbox((0, 0), s, font=f, stroke_width=stroke)
    return box[2] - box[0] + tracking * max(0, len(s) - 1)


def fit_font(draw, s, kind, size, max_w, stroke_ratio=0.09, tracking=0):
    """Turunkan ukuran font sampai teks muat max_w."""
    while size > 24:
        f = font(kind, size)
        if text_w(draw, s, f, int(size * stroke_ratio), tracking) <= max_w:
            return f, size
        size -= 4
    return font(kind, size), size


def draw_centered(draw, s, y, kind, size, fill, stroke_ratio=0.09, tracking=0, max_w=1000):
    f, size = fit_font(draw, s, kind, size, max_w, stroke_ratio, tracking)
    stroke = max(2, int(size * stroke_ratio))
    w = text_w(draw, s, f, stroke, tracking)
    x = (W - w) / 2
    # bayangan lembut dulu, lalu teks ber-stroke
    draw.text((x + 4, y + 7), s, font=f, fill=(0, 0, 0, 200), stroke_width=stroke,
              stroke_fill=(0, 0, 0, 200))
    if tracking:
        cx = x
        for ch in s:
            draw.text((cx, y), ch, font=f, fill=fill + (255,), stroke_width=stroke,
                      stroke_fill=(0, 0, 0, 255))
            cx += draw.textlength(ch, font=f) + tracking
    else:
        draw.text((x, y), s, font=f, fill=fill + (255,), stroke_width=stroke,
                  stroke_fill=(0, 0, 0, 255))
    box = draw.textbbox((0, 0), s, font=f, stroke_width=stroke)
    return box[3] - box[1]


def _alpha_band(height, alpha_at):
    """Band hitam selebar frame dengan alpha per baris dari fungsi alpha_at(r)."""
    col = Image.new("L", (1, height))
    col.putdata([max(0, min(255, int(alpha_at(y / height)))) for y in range(height)])
    band = Image.new("RGBA", (W, height), (0, 0, 0, 255))
    band.putalpha(col.resize((W, height)))
    return band


def gradient_band(img, y0, height, max_alpha, fade_in=0.32, fade_out=0.72):
    """Gradasi hitam feather (naik, datar, turun) selebar frame."""
    def alpha_at(r):
        if r < fade_in:
            return max_alpha * (r / fade_in)
        if r > fade_out:
            return max_alpha * (1 - (r - fade_out) / (1 - fade_out))
        return max_alpha
    img.alpha_composite(_alpha_band(height, alpha_at), (0, y0))


def bottom_shadow(img, height=560, max_alpha=77):
    """Shadow bawah untuk core-edit: alpha maksimum 30% (77/255), naik ke bawah."""
    img.alpha_composite(_alpha_band(height, lambda r: max_alpha * r ** 1.4),
                        (0, H - height))


def draw_pill(draw, text):
    if not text:
        return
    f, size = fit_font(draw, text, "bold", 46, 760, stroke_ratio=0)
    tw = text_w(draw, text, f)
    pad_x, pad_y = 44, 20
    bw, bh = tw + pad_x * 2, size + pad_y * 2
    x, y = (W - bw) / 2, H - 118 - bh
    draw.rounded_rectangle([x + 4, y + 8, x + bw + 4, y + bh + 8], radius=bh // 2,
                           fill=(0, 0, 0, 140))
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=bh // 2, fill=(18, 18, 18, 242))
    draw.text(((W - tw) / 2, y + pad_y - 4), text, font=f, fill=WHITE + (255,))


def draw_watermark(draw, handle, style):
    if not handle:
        return
    if style == "hook-typography":
        f = font("bold", 46)
        draw.text((52, 62), handle, font=f, fill=(255, 255, 255, 242),
                  stroke_width=3, stroke_fill=(0, 0, 0, 220))
        draw_centered(draw, handle, H - 104, "bold", 38, WHITE, stroke_ratio=0.05)
    elif style == "core-edit":
        # di atas shadow bawah, di bawah lyric
        draw_centered(draw, handle, H - 250, "bold", 40, WHITE, stroke_ratio=0.05)
    elif style == "herald":
        # di bawah banner campaign
        draw_centered(draw, handle, H - 84, "bold", 40, WHITE, stroke_ratio=0.05)


def wrap(draw, s, kind, size, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if text_w(draw, trial, font(kind, size), int(size * 0.09)) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_caption(draw, cap, y):
    """Caption tipografi: token per kata (ukuran/warna/serif beda) atau teks polos."""
    if "lines" in cap:
        cy = y
        for line in cap["lines"]:
            widths = []
            for tok in line:
                kind = "serif_italic" if tok.get("i") else "black"
                f = font(kind, tok.get("s", 92))
                widths.append(text_w(draw, tok["t"], f, max(4, int(tok.get("s", 92) / 11))))
            total = sum(widths) + 18 * (len(line) - 1)
            x = (W - total) / 2
            line_h = 0
            for tok, tw in zip(line, widths):
                size = tok.get("s", 92)
                kind = "serif_italic" if tok.get("i") else "black"
                color = tok.get("c", "#FFFFFF")
                rgb = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
                s = tok["t"] if tok.get("i") else tok["t"].upper()
                draw.text((x, cy), s, font=font(kind, size), fill=rgb + (255,),
                          stroke_width=max(4, int(size / 11)), stroke_fill=(0, 0, 0, 255))
                x += tw + 18
                line_h = max(line_h, size)
            cy += int(line_h * 1.08)
        return
    size = cap.get("size", 92)
    color = cap.get("color", "#FFFFFF")
    rgb = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    cy = y
    for line in wrap(draw, cap["text"].upper(), "black", size, 1000)[:2]:
        cy += draw_centered(draw, line, cy, "black", size, rgb) + 6


def build_overlay(job, t):
    """Satu frame overlay transparan untuk keadaan aktif pada detik t."""
    style = job.get("style", "hook-typography")
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    hook_off = job.get("hook_off", 4.6 if style == "hook-typography" else 3.0)
    hook_on = t < hook_off

    if style == "hook-typography":
        if hook_on:
            gradient_band(img, 1060, 460, 210)
            draw = ImageDraw.Draw(img)
            if job.get("hook_top"):
                draw_centered(draw, job["hook_top"].upper(), 1160, "black", 66, WHITE,
                              stroke_ratio=0.15, tracking=3)
            if job.get("hook_bottom"):
                draw_centered(draw, job["hook_bottom"].upper(), 1245, "black_italic", 168,
                              RED, stroke_ratio=0.095)
        for cap in job.get("captions", []):
            if cap["start"] <= t < cap["end"]:
                draw_caption(draw, cap, 905 if hook_on else 1010)
        draw_pill(draw, job.get("pill_text", ""))
    elif style == "core-edit":
        bottom_shadow(img)
        draw = ImageDraw.Draw(img)
        if hook_on and job.get("hook_top"):
            draw_centered(draw, job["hook_top"], 1080, "black_italic", 76, WHITE)
        for line in job.get("lyrics", []):
            if line["start"] <= t < line["end"]:
                draw_centered(draw, line["text"], H - 420, "bold", 56, WHITE,
                              stroke_ratio=0.07)
        for cap in job.get("captions", []):
            if cap["start"] <= t < cap["end"]:
                draw_caption(draw, cap, 905)
    elif style == "herald":
        if hook_on and job.get("hook_top"):
            cy = 46
            for line in wrap(draw, job["hook_top"].upper(), "black", 94, 1020)[:2]:
                cy += draw_centered(draw, line, cy, "black", 94, WHITE,
                                    stroke_ratio=0.06) + 4
        for cap in job.get("captions", []):
            if cap["start"] <= t < cap["end"]:
                draw_caption(draw, cap, 1180)
    draw_watermark(draw, job.get("handle", "@yourhandle"), style)
    return img


def segment_boundaries(job, dur):
    pts = {0.0, dur}
    style = job.get("style", "hook-typography")
    pts.add(job.get("hook_off", 4.6 if style == "hook-typography" else 3.0))
    for key in ("captions", "lyrics"):
        for item in job.get(key, []):
            pts.add(float(item["start"]))
            pts.add(float(item["end"]))
    pts = sorted(p for p in pts if 0 <= p <= dur)
    return [(pts[i], pts[i + 1]) for i in range(len(pts) - 1) if pts[i + 1] - pts[i] > 0.01]


def probe_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def render(job, base_dir="."):
    src = os.path.join(base_dir, job["source"])
    out_path = os.path.join(base_dir, job.get("output", "out.mp4"))
    start = float(job.get("start", 0))
    end = float(job["end"]) if job.get("end") else probe_duration(src)
    dur = end - start
    style = job.get("style", "hook-typography")
    focus_x = float(job.get("focus_x", 0.5))
    mute = job.get("mute", style == "core-edit")

    grade = {
        "hook-typography": "eq=saturation=1.15:contrast=1.05",
        "core-edit": "eq=saturation=0.92:contrast=1.06,colorbalance=rs=-0.08:gs=-0.02:bs=0.12",
        "herald": "eq=saturation=1.18:contrast=1.06:brightness=0.02",
    }[style]

    with tempfile.TemporaryDirectory() as tmp:
        segments = segment_boundaries(job, dur)
        overlay_files = []
        for i, (s, e) in enumerate(segments):
            p = os.path.join(tmp, f"ov{i}.png")
            build_overlay(job, (s + e) / 2).save(p)
            overlay_files.append(p)

        # Overlay per segmen digabung jadi satu stream gambar (concat demuxer)
        # supaya ffmpeg cukup satu kali overlay, bukan satu per segmen.
        concat_path = os.path.join(tmp, "overlays.txt")
        with open(concat_path, "w") as fh:
            for p, (s, e) in zip(overlay_files, segments):
                fh.write(f"file '{p}'\nduration {e - s:.3f}\n")
            fh.write(f"file '{overlay_files[-1]}'\n")

        cmd = ["ffmpeg", "-y", "-v", "error", "-i", src,
               "-f", "concat", "-safe", "0", "-i", concat_path]
        banner_idx = None
        if style == "herald" and job.get("banner_image"):
            cmd += ["-loop", "1", "-i", os.path.join(base_dir, job["banner_image"])]
            banner_idx = 2
        if mute:
            cmd += ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]

        fc = [f"[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS,"
              f"scale=1080:1920:force_original_aspect_ratio=increase,"
              f"crop=1080:1920:x='(iw-1080)*{focus_x}':y='(ih-1920)*0.25',"
              f"{grade},fps=30,format=yuv420p[v0]"]
        cur = "v0"
        if banner_idx is not None:
            fc.append(f"[{banner_idx}:v]scale=1000:-1[banner]")
            fc.append(f"[{cur}][banner]overlay=x=(W-w)/2:y=H-h-96[vb]")
            cur = "vb"
        fc.append("[1:v]fps=30,format=rgba[ov]")
        fc.append(f"[{cur}][ov]overlay=0:0:shortest=0[vout]")
        cur = "vout"

        if mute:
            audio_in = 2 + (1 if banner_idx is not None else 0)
            fc.append(f"[{audio_in}:a]atrim=0:{dur},asetpts=PTS-STARTPTS[aout]")
        else:
            beeps = job.get("beeps", [])
            if beeps:
                cond = "+".join(f"between(t,{b['start']},{b['end']})" for b in beeps)
                fc.append(f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS,"
                          f"volume='if({cond},0,1)':eval=frame[amain]")
                fc.append(f"sine=frequency=1000:sample_rate=48000,atrim=0:{dur},"
                          f"volume='if({cond},0.25,0)':eval=frame[abeep]")
                fc.append("[amain][abeep]amix=inputs=2:duration=first:normalize=0[a0]")
            else:
                fc.append(f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS[a0]")
            fc.append("[a0]loudnorm=I=-14:TP=-1:LRA=11[aout]")

        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        cmd += ["-filter_complex", ";".join(fc), "-map", f"[{cur}]", "-map", "[aout]",
                "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out_path]
        subprocess.run(cmd, check=True)
    print(f"OK {out_path} ({dur:.2f}s, 1080x1920, style={style})")
    return out_path


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("pakai: python3 renderer/render_clip.py <job.json>")
    job_file = sys.argv[1]
    with open(job_file) as fh:
        job = json.load(fh)
    render(job, base_dir=os.path.dirname(os.path.abspath(job_file)))
