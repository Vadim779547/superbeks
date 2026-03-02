from fuzzywuzzy import fuzz
import asyncio
import datetime
from aiogram import Bot, Dispatcher, F, Router, types
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, user, InputMediaPhoto, ReplyKeyboardRemove
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types.input_file import FSInputFile
from pyexpat.errors import messages
bot = Bot(token="8305559168:AAGoSkRnHi7v6fLiuc3qTkhbD3LpcrIeyq0")
dp = Dispatcher()
router = Router()
v = [
    "бексултан", "бекс", "бексу", "бекса", "бексик",
    "beksultan", "beks", "bekss"
]
T = 70
def is_beks(t: str) -> bool:
    if not t:
        return False

    t = t.lower()
    w = t.split()

    for w1 in w:
        for name in v:
            s = fuzz.ratio(w1, name)
            if s >= T:
                return True

    return False

#@dp.message(CommandStart())
#async def start(message: Message):
#    await message.answer("я бот который отвечает на имя бексултан, напиши это и я отвечу или не пиши, похуй вообще")
@router.message(F.chat.type.in_({"group", "supergroup"}))
async def ok(message: Message):
    if message.from_user.is_bot == True:
        return
    if not message.text and not message.caption:
        return
    else:
        text = (message.text or message.caption).lower()
        if is_beks(text):
            await message.reply("секс")
#        else:
#            await message.answer("я не буду отвечать на это")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())