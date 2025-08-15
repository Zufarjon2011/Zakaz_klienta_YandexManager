import time
from aiogram import Bot, Dispatcher, executor, types
import requests
from bs4 import BeautifulSoup as BS

TOKEN = "7743900504:AAGvbFq0sHNoo6cCeihLCMvrV44uCUFYPj8"
bot = Bot(token=TOKEN, parse_mode=types.ParseMode.HTML)
dp = Dispatcher(bot)

BASE_URL = "https://market.yandex.uz/search?text="

def parse_yandex(query):
    url = BASE_URL + query
    html = requests.get(url).text
    soup = BS(html, "html.parser")
    block = soup.find_all("div", class_="_1H-VK")

    results = []
    for e in block:
        name_tag = e.find("span", class_="ds-text ds-text_lineClamp_2 ds-text_weight_med ds-text_color_text-primary ds-text_typography_text ds-text_text_normal ds-text_text_med ds-text_lineClamp")
        price_tag = e.find("span", class_="ds-text ds-text_weight_bold ds-text_color_price-sale ds-text_typography_headline-5 ds-text_headline-5_tight ds-text_headline-5_bold")
        rating_tag = e.find("span", class_="ds-text ds-text_lineClamp_1 ds-text_weight_reg ds-text_color_text-secondary ds-text_proportional ds-text_typography_text ds-text_text_tight ds-text_text_reg ds-text_lineClamp")
        link_tag = e.find("a", href=True)
        img_tag = e.find("img")

        name = name_tag.get_text() if name_tag else name_tag
        price = price_tag.get_text() if price_tag else "Цена не указана"
        rating = rating_tag.get_text() if rating_tag else "Нет оценки"
        link = "https://market.yandex.uz" + link_tag["href"] if link_tag else "Нет ссылки"

        img_url = None
        if img_tag:
            if img_tag.get("src"):
                img_url = img_tag["src"]
            elif img_tag.get("srcset"):
                img_url = img_tag["srcset"].split(" ")[0]
            if img_url and img_url.startswith("/"):
                img_url = "https://market.yandex.uz" + img_url

        results.append({
            "name": name,
            "price": price,
            "rating": rating,
            "link": link,
            "img_url": img_url
        })

    return results

@dp.message_handler(commands=['start'])
async def start_handler(message: types.Message):
    await message.answer("Введите название товара, который хотите найти:")

@dp.message_handler()
async def search_handler(message: types.Message):
    categoryy = message.text.strip()
    products = parse_yandex(categoryy)

    if not products:
        await message.answer("Товары не найдены.")
        return

    for product in products:
        time.sleep(0.5)
        await bot.send_photo(
            chat_id=message.chat.id,
            photo=product["img_url"] if product["img_url"] else "https://via.placeholder.com/200",
            caption=(
                f"<b>{product['name']}</b>\n"
                f"Цена: {product['price']}\n"
                f"Рейтинг: {product['rating']}\n"
                f"<a href='{product['link']}'>Перейти к товару</a>"
            )
        )

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
