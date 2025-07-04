import os
from PIL import Image, ImageDraw, ImageFont
import argparse

def add_text_watermark(input_path, output_path, text, position='bottom_right', font_size=80, opacity=128, margin=10):
    image = Image.open(input_path).convert("RGBA")
    txt_layer = Image.new("RGBA", image.size, (255,255,255,0))
    draw = ImageDraw.Draw(txt_layer)

    font_path = "/System/Library/Fonts/PingFang.ttc"
    font = ImageFont.truetype(font_path, font_size)
    text_size = draw.textbbox((0,0), text, font=font)
    text_width, text_height = text_size[2], text_size[3]

    if position == 'bottom_right':
        x = image.width - text_width - margin
        y = image.height - text_height - margin
    elif position == 'center':
        x = (image.width - text_width) // 2
        y = (image.height - text_height) // 2
    else:
        x, y = margin, margin

    opacity = 255  # 完全不透明
    draw.text((50, 50), text, font=font, fill=(255, 0, 0, opacity))
    combined = Image.alpha_composite(image, txt_layer)
    combined.convert("RGB").save(output_path)

def add_image_watermark(input_path, output_path, watermark_path, position='bottom_right', scale=0.25, opacity=128, margin=10):
    base = Image.open(input_path).convert("RGBA")
    watermark = Image.open(watermark_path).convert("RGBA")

    wm_width = int(base.width * scale)
    wm_height = int(watermark.height * (wm_width / watermark.width))
    watermark = watermark.resize((wm_width, wm_height), Image.Resampling.LANCZOS)

    alpha = watermark.split()[3].point(lambda p: p * opacity // 255)
    watermark.putalpha(alpha)

    if position == 'bottom_right':
        x = base.width - watermark.width - margin
        y = base.height - watermark.height - margin
    elif position == 'center':
        x = (base.width - watermark.width) // 2
        y = (base.height - watermark.height) // 2
    else:
        x, y = margin, margin

    base.paste(watermark, (x, y), watermark)
    base.convert("RGB").save(output_path)

def batch_watermark(folder, output_folder, text=None, image=None):
    os.makedirs(output_folder, exist_ok=True)
    for filename in os.listdir(folder):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            input_file = os.path.join(folder, filename)
            output_file = os.path.join(output_folder, filename)
            if text:
                add_text_watermark(input_file, output_file, text)
            elif image:
                add_image_watermark(input_file, output_file, image)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Python 图片水印工具")
    parser.add_argument("input", help="图片文件夹路径")
    parser.add_argument("--output", default="output", help="输出文件夹")
    parser.add_argument("--text", help="文字水印内容")
    parser.add_argument("--image", help="图片水印路径")
    args = parser.parse_args()

    if not args.text and not args.image:
        print("❌ 请提供 --text 或 --image 参数用于添加水印")
        exit(1)

    batch_watermark(args.input, args.output, text=args.text, image=args.image)
