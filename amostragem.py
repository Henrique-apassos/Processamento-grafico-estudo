import numpy as np
from PIL import Image, ImageFilter

def pyrdown(img):
    pixels = np.asanyarray(img, np.uint8)
    h, w, c = pixels.shape
    nh, nw = h//2, w//2
    npixels = np.zeros((nh, nw, c), np.uint8)
    
    for i in range(nh):
        for j in range(nw):
            npixels[i, j, :] = pixels[2*i, 2*j, :]
    return Image.fromarray(npixels)

if __name__ == "__main__":
    img = Image.open("Henrique2593.JPG")
    result = pyrdown(pyrdown(img.filter(ImageFilter.BoxBlur(1))).filter(ImageFilter.BoxBlur(1))) # O filtro é para reduzir o aliasing
    result.show()