"""
1분 샘플 타이머 영상 (스타일 확인용)
"""

import os
from PIL import Image, ImageDraw, ImageFont
import subprocess
from pathlib import Path

# === 설정 ===
DURATION_MINUTES = 60  # 60분 버전
WIDTH = 1920
HEIGHT = 1080
FPS = 30

# 색상 (미니멀/모던 스타일)
BG_COLOR = (250, 248, 245)  # 따뜻한 오프화이트
TEXT_COLOR = (45, 45, 45)  # 진한 차콜
ACCENT_COLOR = (180, 160, 140)  # 베이지 브라운
PROGRESS_BG = (235, 230, 225)  # 연한 베이지
PROGRESS_FILL = (120, 100, 80)  # 진한 브라운

# 폴더 설정
OUTPUT_DIR = Path("D:/claude code/timer_frames_sample")
OUTPUT_VIDEO = Path("D:/claude code/60min_timer_1080p.mp4")

def get_font(size):
    """시스템 폰트 로드"""
    font_paths = [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def get_bold_font(size):
    """볼드 폰트 로드"""
    font_paths = [
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return get_font(size)

def create_frame(seconds_remaining, total_seconds):
    """단일 프레임 생성"""
    img = Image.new('RGB', (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # 시간 계산
    minutes = seconds_remaining // 60
    seconds = seconds_remaining % 60
    time_text = f"{minutes:02d}:{seconds:02d}"

    # 진행률 계산
    progress = 1 - (seconds_remaining / total_seconds)

    # === 메인 타이머 텍스트 ===
    main_font = get_bold_font(280)

    # 텍스트 크기 계산
    bbox = draw.textbbox((0, 0), time_text, font=main_font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # 중앙 위치 (약간 위로)
    x = (WIDTH - text_width) // 2
    y = (HEIGHT - text_height) // 2 - 80

    # 부드러운 그림자
    shadow_offset = 4
    shadow_color = (220, 215, 210)
    draw.text((x + shadow_offset, y + shadow_offset), time_text, font=main_font, fill=shadow_color)

    # 메인 텍스트
    draw.text((x, y), time_text, font=main_font, fill=TEXT_COLOR)

    # === 진행 바 ===
    bar_width = 600
    bar_height = 8
    bar_x = (WIDTH - bar_width) // 2
    bar_y = y + text_height + 100

    # 진행 바 배경 (둥근 모서리)
    draw.rounded_rectangle(
        [bar_x, bar_y, bar_x + bar_width, bar_y + bar_height],
        radius=4,
        fill=PROGRESS_BG
    )

    # 진행 바 채우기
    fill_width = int(bar_width * progress)
    if fill_width > 0:
        draw.rounded_rectangle(
            [bar_x, bar_y, bar_x + fill_width, bar_y + bar_height],
            radius=4,
            fill=PROGRESS_FILL
        )

    # === 타이머 제목 텍스트 ===
    sub_font = get_font(32)

    if seconds_remaining == 0:
        sub_text = "Time's up!"
    else:
        sub_text = f"{DURATION_MINUTES} Minute Timer"

    sub_bbox = draw.textbbox((0, 0), sub_text, font=sub_font)
    sub_width = sub_bbox[2] - sub_bbox[0]
    sub_x = (WIDTH - sub_width) // 2
    sub_y = bar_y + 60

    draw.text((sub_x, sub_y), sub_text, font=sub_font, fill=ACCENT_COLOR)

    # === 진행률 표시 ===
    percent_font = get_font(24)
    percent_text = f"{progress * 100:.1f}%"
    percent_bbox = draw.textbbox((0, 0), percent_text, font=percent_font)
    percent_x = (WIDTH - (percent_bbox[2] - percent_bbox[0])) // 2
    percent_y = sub_y + 45  # 간격 조정

    draw.text((percent_x, percent_y), percent_text, font=percent_font, fill=ACCENT_COLOR)

    # === 장식 요소 (미니멀한 원) ===
    draw.ellipse([60, 60, 90, 90], fill=PROGRESS_BG)
    draw.ellipse([100, 80, 120, 100], fill=(240, 235, 230))
    draw.ellipse([WIDTH-90, HEIGHT-90, WIDTH-60, HEIGHT-60], fill=PROGRESS_BG)
    draw.ellipse([WIDTH-120, HEIGHT-100, WIDTH-100, HEIGHT-80], fill=(240, 235, 230))

    return img

def main():
    print("=" * 50)
    print("1분 샘플 타이머 영상 생성")
    print("=" * 50)

    OUTPUT_DIR.mkdir(exist_ok=True)

    total_seconds = DURATION_MINUTES * 60
    total_frames = total_seconds * FPS

    print(f"\n프레임 생성 중...")

    frame_count = 0
    for second in range(total_seconds + 1):
        seconds_remaining = total_seconds - second
        img = create_frame(seconds_remaining, total_seconds)

        for f in range(FPS):
            if frame_count >= total_frames:
                break
            frame_path = OUTPUT_DIR / f"frame_{frame_count:07d}.png"
            img.save(frame_path, 'PNG')
            frame_count += 1

        if second % 10 == 0:
            print(f"  {second}초 완료...")

    # 마지막 프레임 추가
    final_img = create_frame(0, total_seconds)
    for f in range(FPS * 2):
        frame_path = OUTPUT_DIR / f"frame_{frame_count:07d}.png"
        final_img.save(frame_path, 'PNG')
        frame_count += 1

    print("\n영상 인코딩 중...")

    ffmpeg_cmd = [
        'ffmpeg', '-y',
        '-framerate', str(FPS),
        '-i', str(OUTPUT_DIR / 'frame_%07d.png'),
        '-c:v', 'libx264',
        '-preset', 'medium',
        '-crf', '18',
        '-pix_fmt', 'yuv420p',
        '-movflags', '+faststart',
        str(OUTPUT_VIDEO)
    ]

    result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)

    if result.returncode == 0:
        print(f"\n완료! 파일: {OUTPUT_VIDEO}")
        size_mb = OUTPUT_VIDEO.stat().st_size / (1024 * 1024)
        print(f"크기: {size_mb:.1f} MB")
    else:
        print(f"에러: {result.stderr}")

    # 임시 파일 정리
    print("\n임시 파일 정리 중...")
    for f in OUTPUT_DIR.glob("*.png"):
        f.unlink()
    OUTPUT_DIR.rmdir()
    print("정리 완료!")

if __name__ == "__main__":
    main()
