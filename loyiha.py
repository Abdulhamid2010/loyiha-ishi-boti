import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

TOKEN = "8487599402:AAHbG0u7H2XI9zCvdKUSo-NDQ3jsv0BwPTE"
bot = Bot(token=TOKEN)
dp = Dispatcher()

allowed_users = [
    7997652702, 5474407510, 6163218781,
    6556750018, 6405694392, 6183363496,
    547577939, 1716549072
]

# Asosiy menyu
asosiy_menyu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Mahsulotlar")],
        [KeyboardButton(text="Savatcha"), KeyboardButton(text="Buyurtmalarim")],
        [KeyboardButton(text="Aloqa")]
    ],
    resize_keyboard=True
)

# Savat menyusi
savatchaga_qoshish_tugmasi = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Savatgaqoshish")],
        [KeyboardButton(text="Orqaga")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start_handler(msg: Message):
    if msg.from_user.id in allowed_users:
        await msg.answer(
            f"Assalomu alaykum!\nBu ID aniqlovchi bot.\nSizning ID: {msg.from_user.id}",
            reply_markup=asosiy_menyu
        )
    else:
        await msg.answer("Sizga bu botga kirishga ruxsat yoq!\nAdmin: @Outofthisworld1308")

# Mahsulotlar (oxirgi rasm ishlaydi)
@dp.message(F.text == "Mahsulotlar")
async def mahsulotni_korsatish(msg: Message):
    await msg.answer_photo(
        photo="https://domino.ua/media/iopt/catalog/product/cache/1338d3702d6df92e886ded663f0927b0/1/8/180823-2.webp",
        caption="kepka megic kepka 100som\nHolati: Mavjud",
        reply_markup=savatchaga_qoshish_tugmasi
    )

@dp.message(F.text == "Savatgaqoshish")
async def savatga_qoshish(msg: Message):
    await msg.answer(
        "Mahsulot savatchaga qoshildi ",
        reply_markup=asosiy_menyu
    )

@dp.message(F.text == "Orqaga")
async def orqaga(msg: Message):
    await msg.answer(
        "Asosiy menyuga qaytdingiz",
        reply_markup=asosiy_menyu
    )

@dp.message(F.text == "Savatcha")
async def savatchani_korsatish(msg: Message):
    await msg.answer("Savatchangiz:\nOlma — 1 kg\nJami: 10 000 som")

@dp.message(F.text == "Buyurtmalarim")
async def buyurtmalar(msg: Message):
    await msg.answer("Buyurtma tayyorlanmoqda, kutib turing.")

@dp.message(F.text == "Aloqa")
async def aloqa(msg: Message):
    await msg.answer("Telefon: 99-762-82-11\nAdmin: @Outofthisworld1308")

# Fayllarni saqlash (papkalarni oldindan yaratish shart!)
@dp.message(F.photo)
async def save_photo(msg: Message):
    file_id = msg.photo[-1].file_id
    try:
        await msg.bot.download(file_id, f"media/photo/{file_id}.jpg")
        await msg.answer("Rasm saqlandi")
    except FileNotFoundError:
        await msg.answer("Xato: 'media/photo' papkasi mavjud emas!")

@dp.message(F.voice)
async def save_voice(msg: Message):
    file_id = msg.voice.file_id
    try:
        await msg.bot.download(file_id, f"media/voice/{file_id}.ogg")
        await msg.answer("Voice saqlandi")
    except FileNotFoundError:
        await msg.answer("Xato: 'media/voice' papkasi mavjud emas!")

@dp.message(F.video)
async def save_video(msg: Message):
    file_id = msg.video.file_id
    try:
        await msg.bot.download(file_id, f"media/video/{file_id}.mp4")
        await msg.answer("Video saqlandi")
    except FileNotFoundError:
        await msg.answer("Xato: 'media/video' papkasi mavjud emas")

async def main():
    print("Bot ishga tushdi")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
