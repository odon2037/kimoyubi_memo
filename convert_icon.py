
from PIL import Image
import sys

def convert_png_to_ico(png_path, ico_path):
    try:
        img = Image.open(png_path)
        # Resize to various standard sizes
        icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        img.save(ico_path, format='ICO', sizes=icon_sizes)
        print(f"Successfully converted {png_path} to {ico_path} with multiple sizes")
    except Exception as e:
        print(f"Error converting: {e}")
        sys.exit(1)

if __name__ == "__main__":
    convert_png_to_ico(r"c:\Users\uname\Documents\13_odon_soft\sakura\installer\installer_icon.png", r"c:\Users\uname\Documents\13_odon_soft\sakura\installer\installer_icon.ico")
