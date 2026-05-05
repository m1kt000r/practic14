#7.1

from PIL import Image

img = Image.open("../ccf7a86d37854b4e911c67a6d10c024b.jpg")
cropped = img.crop((100,100,500,400))
cropped.save("cropped_image.jpg")
cropped.show()