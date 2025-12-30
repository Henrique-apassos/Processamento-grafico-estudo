from PIL import Image
image = Image.open("Henrique2593.JPG")
print(image.getpixel((500,500)))