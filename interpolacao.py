import numpy as np
from PIL import Image

# Interpolação Nearest Neighbor
def resize_NN_channel(pixels, nsize):
    # nsize é da forma (h, w)
    nh, nw = nsize
    height, width = pixels.shape[0], pixels.shape[1]

    npixels = np.zeros(nsize, np.uint8)
    dx = (width-1) / (nw - 1)
    dy = (height-1) / (nh - 1)

    for i in range(nh):
        for j in range(nw):
            x, y = j*dx, i*dy
            intx, inty = int(x), int(y)
            distx, disty = x - intx, y - inty
            if distx > 0.5:
                intx += 1
            if disty > 0.5:
                inty += 1
            npixels[i, j] = pixels[inty, intx]

    return npixels

# Interpolação bilinear
def resize_bilinear_channel(pixels, nsize):
    # nsize é da forma (h, w)
    nh, nw = nsize
    height, width = pixels.shape[0], pixels.shape[1]

    npixels = np.zeros(nsize, np.uint8)
    dx = (width-1) / (nw - 1)
    dy = (height-1) / (nh - 1)

    for i in range(nh):
        for j in range(nw):
            x, y = j*dx, i*dy
            intx, inty = int(x), int(y)
            u, v = x - intx, y - inty

            try:
                A = u * pixels[inty, intx] + (1 - u) * pixels[inty, intx + 1]
                B = u * pixels[inty + 1, intx] + (1 - u) * pixels[inty + 1, intx + 1]

                npixels[i, j] = v * A + (1 - v) * B
            except IndexError as e:
                # Efeito de borda tratado de forma "preguçosa"
                x = width-1 if intx+1 == width else intx+1
                y = height-1 if inty+1 == height else inty+1
                npixels[i,j] = pixels[y,x]


    return npixels

def resize(img, nsize):
    # pixels = (h, w, c)
    pixels = np.transpose(np.asanyarray(img, np.uint8), (2, 0, 1))
    channels = pixels.shape[0]
    nh, nw = nsize
    npixels = np.zeros((channels, nh, nw), np.uint8)
    
    for c in range(channels):
        npixels[c] = resize_bilinear_channel(pixels[c], nsize) # Função de redimencionamento

    return Image.fromarray(np.transpose(npixels, (1,2,0)))

if __name__ == "__main__":
    img = Image.open("Henrique2593.JPG")
    newimg = resize(img, (512, 768))
    newimg.show()