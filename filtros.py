from PIL import Image, ImageFilter
from math import sqrt
import numpy as np

def show_vertical(im1, im2):
    im = Image.fromarray(np.vstack((np.array(im1), np.array(im2))))
    im.show()

def show_edges(filename, direction='x', offset=0):
    # Aplica um filtro de Sobel à imagem
    original = Image.open(filename).convert("L")
    if direction == 'x':
        filtered = original.filter(ImageFilter.Kernel(
            (3,3),
            [-1, 0, 1,
             -2, 0, 2,
             -1, 0, 1],
             1,
             offset
        ))
    elif direction == 'y':
        filtered = original.filter(ImageFilter.Kernel(
            (3,3),
            [-1, -2, -1,
             0, 0, 0,
             1, 2, 1],
             1,
             offset
        ))
    else:
        vsobel = original.filter(ImageFilter.Kernel(
            (3,3),
            [-1, 0, 1,
             -2, 0, 2,
             -1, 0, 1],
             1,
             offset
        ))
        hsobel = original.filter(ImageFilter.Kernel(
            (3,3),
            [-1, -2, -1,
             0, 0, 0,
             1, 2, 1],
             1,
             offset
        ))
        w, h =original.size
        filtered = Image.new('L', (w, h))
        
        for i in range(w):
            for j in range(h):
                value = sqrt((vsobel.getpixel((i,j)))**2 + (hsobel.getpixel((i,j))**2))
                value = int(min(value, 255))
                filtered.putpixel((i,j), value)
    filtered.show()

def blur_filter(filepath):
    img = Image.open(filepath)
    filtered = img.filter(ImageFilter.BoxBlur(16))
    # filtered2 = img.filter(ImageFilter.GaussianBlur)

    filtered.show()
    # show_vertical(filtered2, filtered)

if __name__ == "__main__":
   show_edges("Henrique2720.JPG", 'a', 0)