from io import BytesIO

from PIL import Image

SPRITE_WIDTH: int = 60
ITEM_SPRITE_SIZE: int = 30  
POKE_SPRITE_SIZE: int = 30  
ALPHA_THRESHOLD: int = 128
RESET: str = "\x1b[0m"

def bytes_to_image_rbga(img_bytes:bytes) -> Image.Image:
    bytes_img = BytesIO(img_bytes)
    img:Image.Image = Image.open(bytes_img).convert("RGBA")
    
    #for debugging
    #img.show()
    
    return img

def crop_image(img: Image.Image) -> Image.Image:
    img = img.crop(img.getbbox())
    
    # for debugging
    #img.show()
    
    return img

def image_resize(
    image: Image.Image,
    new_width: int = SPRITE_WIDTH,
    resample: Image.Resampling = Image.Resampling.LANCZOS,
) -> Image.Image:
    height = round(image.height / image.width * new_width)
    height += height % 2

    return image.resize((new_width, height), resample)


def pixel_pair_to_char(top: tuple[int, int, int, int], bottom: tuple[int, int, int, int]) -> str:
    top_visible = top[3] >= ALPHA_THRESHOLD
    bottom_visible = bottom[3] >= ALPHA_THRESHOLD

    if top_visible and bottom_visible:
        return f"\x1b[38;2;{top[0]};{top[1]};{top[2]}m\x1b[48;2;{bottom[0]};{bottom[1]};{bottom[2]}m▀{RESET}"
    if top_visible:
        return f"\x1b[38;2;{top[0]};{top[1]};{top[2]}m▀{RESET}"
    if bottom_visible:
        return f"\x1b[38;2;{bottom[0]};{bottom[1]};{bottom[2]}m▄{RESET}"
    return " "

def image_to_displayable(
    img_bytes: bytes,
    width: int = SPRITE_WIDTH,
    crop: bool = True,
    resample: Image.Resampling = Image.Resampling.LANCZOS,
) -> str:
    img = bytes_to_image_rbga(img_bytes)
    if crop:
        img = crop_image(img)
    img = image_resize(img, width, resample)

    width, height = img.size
    lines: list[str] = []

    for y in range(0, height, 2):
        line = ""
        for x in range(width):
            first_pixel = img.getpixel((x, y))
            second_pixel = img.getpixel((x, y + 1))
            line += pixel_pair_to_char(first_pixel, second_pixel)
        lines.append(line)  

    return "\n".join(lines)