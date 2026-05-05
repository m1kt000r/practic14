#7.2

from PIL import Image

cards = {
    "новый год": "images.jpg",
    "день рождения": "download.jpg",
    "8 марта": "936x.webp"
}

holiday = input("Какой праздник? ").lower()

if holiday in cards:
    img = Image.open(cards[holiday])
    img.show()
else:
    print("Нет такой открытки")