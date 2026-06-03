#10.1-------------------------------------------------------------------------------------------------------------------
from PIL import Image

img = Image.open("card.jpg")
cropped = img.crop((50, 200, 650, 700))
cropped.save("cropped_card.jpg")
cropped.show()

#10.2-------------------------------------------------------------------------------------------------------------------
from PIL import Image

holidays = {"Новый год": "ny.jpg",
            "День рождения": "birthday.jpg",
            "8 марта": "8mar.jpg",
            "23 февраля": "23feb.jpg"
}

holiday = input("Какой праздник? (Новый год / День рождения / 8 марта / 23 февраля): ")
if holiday in holidays:
    img = Image.open(holidays[holiday])
    img.show()
else:
    print("Такого праздника нет в списке!")

#10.3-------------------------------------------------------------------------------------------------------------------
from PIL import Image, ImageDraw, ImageFont

holidays = {"Новый год": "ny.jpg",
            "День рождения": "birthday.jpg",
            "8 марта": "8mar.jpg",
            "23 февраля": "23feb.jpg"
}

holiday = input("Какой праздник? (Новый год / День рождения / 8 марта / 23 февраля): ")
if holiday in holidays:
    img = Image.open(holidays[holiday])
    name = input("Как зовут того, кого поздравляем? ")
    draw = ImageDraw.Draw(img)
    text = f"{name}, поздравляю!"
    font = ImageFont.truetype("bold.ttf", 50)
    draw.text((40, 30), text, fill="black", font=font)
    img.save("greeting_card.png")
    img.show()
    print("Открытка сохранена как greeting_card.png")
else:
    print("Такого праздника нет!")