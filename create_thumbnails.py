"""
유튜브 썸네일 생성 (1280x720)
"""

import os
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

WIDTH = 1280
HEIGHT = 720

# 색상
BG_COLOR = (250, 248, 245)
TEXT_COLOR = (45, 45, 45)
ACCENT_COLOR = (120, 100, 80)
HIGHLIGHT_COLOR = (200, 180, 160)

def get_font(size):
    font_paths = [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def get_bold_font(size):
    font_paths = [
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return get_font(size)

def create_thumbnail(minutes, output_path):
    img = Image.new('RGB', (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # 배경 장식 (큰 원들)
    draw.ellipse([- 100, -100, 200, 200], fill=(245, 242, 238))
    draw.ellipse([WIDTH-200, HEIGHT-200, WIDTH+100, HEIGHT+100], fill=(245, 242, 238))
    draw.ellipse([WIDTH-150, -50, WIDTH+50, 150], fill=(240, 235, 230))

    # 메인 시간 텍스트
    time_font = get_bold_font(200)
    time_text = f"{minutes:02d}:00"

    bbox = draw.textbbox((0, 0), time_text, font=time_font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (WIDTH - text_width) // 2
    y = (HEIGHT - text_height) // 2 - 60

    # 그림자
    draw.text((x + 4, y + 4), time_text, font=time_font, fill=(230, 225, 220))
    # 메인 텍스트
    draw.text((x, y), time_text, font=time_font, fill=TEXT_COLOR)

    # 서브 텍스트 "MINUTE TIMER"
    sub_font = get_bold_font(48)
    sub_text = f"{minutes} MINUTE TIMER"

    sub_bbox = draw.textbbox((0, 0), sub_text, font=sub_font)
    sub_width = sub_bbox[2] - sub_bbox[0]
    sub_x = (WIDTH - sub_width) // 2
    sub_y = y + text_height + 40

    draw.text((sub_x, sub_y), sub_text, font=sub_font, fill=ACCENT_COLOR)

    # 하단 라인 장식
    line_width = 300
    line_y = sub_y + 70
    line_x = (WIDTH - line_width) // 2
    draw.rounded_rectangle(
        [line_x, line_y, line_x + line_width, line_y + 6],
        radius=3,
        fill=HIGHLIGHT_COLOR
    )

    img.save(output_path, 'PNG', quality=95)
    print(f"Created: {output_path}")

def main():
    print("Creating thumbnails...")

    # 30분 썸네일
    create_thumbnail(30, Path("D:/claude code/thumbnail_30min.png"))

    # 60분 썸네일
    create_thumbnail(60, Path("D:/claude code/thumbnail_60min.png"))

    print("\nDone!")

if __name__ == "__main__":
    main()
