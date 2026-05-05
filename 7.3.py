from PIL import Image, ImageDraw, ImageFont

cards = {
    "новый год": "newyear.jpg",
    "день рождения": "birthday.jpg",
    "8 марта": "88march.webp"
}

holiday = input("Праздник: ").lower()
name = input("Кого поздравить: ")

if holiday in cards:
    img = Image.open(cards[holiday])

    draw = ImageDraw.Draw(img)

    # текст
    text = f"{name}, поздравляю!"

    # шрифт (если не работает — скажи, дам файл)
    font = ImageFont.truetype("arial.ttf", 50)

    # позиция
    width, height = img.size
    position = (width // 4, height - 100)

    # обводка (чтобы выглядело "жирнее")
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            draw.text((position[0] + dx, position[1] + dy), text, font=font, fill="black")

    # основной текст
    draw.text(position, text, font=font, fill="white")

    # сохранить
    img.save("result.png")

    img.show()
else:
    print("Нет такой открытки")