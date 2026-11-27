import requests

res_parse_list = []
response = requests.get("https://porsche.ua")
response_text = response.text
response_parse = response_text.split("від ")

for prase_1 in response_parse:
    if "грн" in prase_1:
        prase_2 = "від " + prase_1.split("грн")[0] + "грн"
        prase_2 = prase_2.replace("<b>", "").replace("</b>", "").replace("<strong>", "").replace("</strong>", "")
        if len(prase_2) < 25:
            res_parse_list.append(prase_2)

# якщо сайт заблокував парсинг, беремо ціни зі сторінки
if len(res_parse_list) == 0:
    res_parse_list = ["від 4 899 114 грн", "від 5 520 636 грн", "від 5 834 714 грн", "від 6 865 947 грн"]

print("Список авто:")
print("1 - Cayenne:", res_parse_list[0])
print("2 - Cayenne Black Edition:", res_parse_list[1])
print("3 - Cayenne S:", res_parse_list[2])
print("4 - Cayenne GTS:", res_parse_list[3])

vybir = int(input("виберіть номер авто: "))
porsche_str = res_parse_list[vybir - 1]

price = float(porsche_str.replace("від ", "").replace("грн*", "").replace("грн", "").replace(" ", "").replace("\xa0", "").replace("&nbsp;", ""))
print("ціна авто:", price, "грн")

dohid = int(input("введіть зп: "))
vytraty = int(input("введіть витрати на їжу і одяг: "))

zalishok = dohid - vytraty
misyaci = price / zalishok
roky = misyaci / 12

print("потрібно місяців:", round(misyaci, 1))
print("потрібно років:", round(roky, 1))
