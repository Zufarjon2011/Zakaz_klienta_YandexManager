import requests
from bs4 import BeautifulSoup as BS

URL = "https://market.yandex.uz/search?text=%D0%BC%D0%B5%D1%85%D0%B0%D0%BD%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F%20%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0&hid=14334315&hid=723088&rs=eJwzsqli5Xj96RXbJ0YpDgaBhYdYJRgUQHyFCRN1NEAMDSDjLyMDEPQygcipYHIFE0gOALgpFMc%2C&rt=9"

html = requests.get(URL).text
soup = BS(html, "html.parser")
block = soup.find_all("div", class_="_1H-VK")
for e in block:
    name = e.find("span", class_="ds-text ds-text_lineClamp_2 ds-text_weight_med ds-text_color_text-primary ds-text_typography_text ds-text_text_normal ds-text_text_med ds-text_lineClamp").get_text()
    price = e.find("span", class_="ds-text ds-text_weight_bold ds-text_color_price-sale ds-text_typography_headline-5 ds-text_headline-5_tight ds-text_headline-5_bold").get_text()
    rating_tag = e.find("span", class_="ds-text ds-text_lineClamp_1 ds-text_weight_reg ds-text_color_text-secondary ds-text_proportional ds-text_typography_text ds-text_text_tight ds-text_text_reg ds-text_lineClamp")
    link_tag = e.find("a", href=True)
    img_tag = e.find("img")
    if img_tag:
        if img_tag.get("src"):
            img_url = img_tag["src"]
        elif img_tag.get("srcset"):
            img_url = img_tag["srcset"].split(" ")[0]
        else:
            img_url = "нет изображения"

        # добавляем домен, если ссылка относительная
        if img_url.startswith("/"):
            img_url = "https://market.yandex.uz" + img_url
    else:
        img_url = "нет изображения"

    print(img_url)

    if link_tag:
        link = "https://market.yandex.uz" + link_tag["href"]
    else:
        link = "нет ссылки"

    if rating_tag:
        rating = rating_tag.get_text()
    else:
        rating = "нет оценки"
