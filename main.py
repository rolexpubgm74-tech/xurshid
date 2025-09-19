import logging
import sys

from openai import OpenAI
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

API = "8304984185:AAE3c3rLA9axGWjcvlaWUOwgwVq2-tZvEuA"
dp = Dispatcher()

CHAT="sk-6KmMjwAZWZPNEY5WHGsM6MfSsEMHrnAhq5w5pl4uliKc7xTH-6VIT7vNJiw6SBCfy4XeooZIlhDNMGZN741qeg"
client = OpenAI(
  base_url="https://api.langdock.com/openai/eu/v1",
  api_key=CHAT
)
def chatbot(s:str):
    completion = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[
        {"role": "user", "content": f"{s}"}
      ]
    )

    return (completion.choices[0].message.content)
@dp.message(Command(commands=["start"]))
async def start(message: Message):
    await message.answer(f"Assalomu allekum, {message.from_user.full_name}!")

@dp.message()
async def message(message: Message):
    try:
        await message.answer(f"{chatbot(message.text)}")
    except:
        await message.answer("XATO QAYDAN URUNIB KO`RING YOKI BOSHQA MA`LUMOT QIDIRING")

async def main():
    bot = Bot(token=API)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())

