from PIL import Image

def triangle(size):
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    image = Image.new("RGB", (size, size), WHITE)

    for x in range(size):
        for y in range(size):
            if x < y:
                image.putpixel((x,y), BLACK)
    return image

def bandeiraFranca(height):
    width = 3*height//2
    BLUE = (0, 85, 164)
    WHITE = (255, 255, 255)
    RED = (239, 65, 53)
    image = Image.new("RGB", (width, height), WHITE)

    offset = width//3
    for x in range(offset):
        for y in range(height):
            image.putpixel((x,y), BLUE)
            image.putpixel((x + 2*offset, y), RED)
    return image

def bandeiraJapao(height):
    width = 3*height//2
    WHITE = (255, 255, 255)
    RED = (173, 35, 51)

    r = 3*height//10
    c = (width//2, height//2)
    image = Image.new("RGB", (width, height), WHITE)

    for x in range(c[0]-r, c[0]+r):
        for y in range(c[1]-r, c[1]+r):
            if (x-c[0])**2 + (y-c[1])**2 <= r**2:
                image.putpixel((x,y), RED)
    return image

def bandeiraBrasil(height):
    BLUE = (48,38,129)
    YELLOW = (255, 203, 0)
    GREEN = (0, 148, 64)
    WHITE = (255, 255, 255)
    width = 10*height//7
    c = (width//2, height//2)
    margin = 17*height//140
    r = height//4

    image = Image.new("RGB", (width, height), GREEN)

    # pintando o losango
    for x in range(margin, width - margin):
        for y in range(margin, height - margin):
            if x <= c[0] and y <= c[1] and (c[1] - y) <= 0.64 * (x - margin):
                image.putpixel((x,y), YELLOW)
            if x > c[0] and y <= c[1] and (c[1] - y) <= -0.64 * (x - c[0]) + c[1] - margin:
                image.putpixel((x,y), YELLOW)
            if x <= c[0] and y > c[1] and (y - c[1]) <= 0.64 * (x - margin):
                image.putpixel((x,y), YELLOW)
            if x > c[0] and y > c[1] and (y - c[1]) <= -0.64 * (x - c[0]) + c[1] - margin:
                image.putpixel((x,y), YELLOW)
    
    # Pintando Circulo
    for x in range(c[0]-r, c[0]+r):
        for y in range(c[1]-r, c[1]+r):
            if(x-c[0])**2 + (y-c[1])**2 <= r**2:
                image.putpixel((x,y), BLUE)
    return image

if __name__ == "__main__":
    bandeira = bandeiraBrasil(700)
    bandeira.show()