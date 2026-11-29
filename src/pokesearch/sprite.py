from io import BytesIO

from PIL import Image

SPRITE_WIDTH: int = 60

def bytes_to_image_rbga(img_bytes:bytes) -> Image.Image:
    bytes_img = BytesIO(img_bytes)
    img:Image.Image = Image.open(bytes_img).convert("RGBA")
    
    #for debugging
    #img.show()
    # 
    return img

def crop_image(img: Image.Image) -> Image.Image:
    img = img.crop(img.getbbox())
    
    # for debugging
    #img.show()
    
    return img

def image_resize(image: Image.Image, new_width:int =SPRITE_WIDTH):
    height = round(image.height / image.width * new_width)
    height += height % 2
    
    return image.resize((new_width, height), Image.Resampling.LANCZOS)