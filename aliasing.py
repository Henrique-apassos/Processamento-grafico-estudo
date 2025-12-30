import numpy as np
from PIL import Image

def circles(x, y, w, n=20):
    r = np.sqrt(x**2 + y**2)
    value = (np.cos(2*np.pi * r/w * n) +1 )/2
    return 255 if 255*value > 127 else 0

def circCenter(x, y, w, n=20):
    r = np.sqrt((x - w/2)**2 + (y - w/2)**2)
    frac = r/np.sqrt(2*w**2)
    value = (np.cos(2*np.pi * r/w * n * frac) +1 )/2
    return 255 if 255*value > 127 else 0

def sample_circle(width = 512,f=circles, n = 20):
    height = width
    pixels = np.zeros((height, width, 3), np.uint8)

    for i in range(height):
        for j in range(width):
            pixels[i, j] = f(j, i, width, n)
    return Image.fromarray(pixels)

if __name__ == "__main__":
    img = sample_circle(1024, circCenter, 100) # Almente o n para ver outros circulos aparecendo (aliasing)
    img.show()