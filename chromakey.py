from PIL import Image

def bluemask(filename):
    img = Image.open(filename)
    hsvimg = img.convert('HSV')
    hue, sat, val = hsvimg.split()
    # Valor de Hue dos limites calculado (ang - 255)/360
    limite_sup = 187 
    limite_inf = 145

    w, h = img.size
    mascara = Image.new('HSV', (w, h),(0, 0, 0))

    for i in range(w):
        for j in range(h):
            if limite_inf < hue.getpixel((i,j)) < limite_sup:
                mascara.putpixel((i,j), (0,0,0))
            else:
                mascara.putpixel((i,j), hsvimg.getpixel((i,j)))
    return mascara

def add_fundo(front, back):
    background = Image.open(back)
    front = front.convert('RGB')
    w, h = front.size
    final = Image.new('RGB', (w, h), (0,0,0))
    for i in range(w):
        for j in range(h):
            if front.getpixel((i,j)) == (0, 0, 0):
                final.putpixel((i,j), background.getpixel((i,j)))
            else:
                final.putpixel((i,j), front.getpixel((i,j)))
    return final
                

if __name__ == "__main__":
    camada = bluemask("Henrique2593.JPG")
    final = add_fundo(camada, "Henrique2720.JPG")
    final.show()