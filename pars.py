import requests
from bs4 import BeautifulSoup
import re


BASE_URL = "https://rksi.ru/schedules?group=65"
response = requests.get(BASE_URL)
soup= BeautifulSoup(response.text, "html.parser")


date_p = r"^(?P<date>\d{1,2}\s+[А-Яа-яё]+),\s*(?P<weekday>[А-Яа-яё]+)"
lesson_p = r"(?m)^(?P<time>\d{2}:\d{2}\s+[—-]\s+\d{2}:\d{2})\n(?P<subject>.+)\n(?P<teacher>[А-ЯЁ][а-яё]+(?:\s[А-ЯЁ][а-яё]+)?\s[А-ЯЁ]\.[А-ЯЁ]\.),\s*ауд\.\s*(?P<room>.+)$"
fpar = soup.find("div", class_="schedule_item")
data = fpar.get_text("\n", strip=True)

# fpar_all = soup.find("div", class_="schedule_box")
# fpar_text_all = fpar_all.text.strip()
# fpar_text_all = fpar_text_all.replace(",", "\n")
# data_all = fpar_text_all.split("\n")



date_match = re.search(date_p, data)
if date_match:
    date = date_match.group("date")
    weekday = date_match.group("weekday")
    print(f"Дата: {date}")
    print(f"День недели: {weekday}")
else:
    print("Дата не найдена")

lesson_match = re.search(lesson_p, data)
if lesson_match:
    time = lesson_match.group("time")
    subject = lesson_match.group("subject")
    teacher = lesson_match.group("teacher")
    room = lesson_match.group("room")
    print(f"Время: {time}")
    print(f"Предмет: {subject}")
    print(f"Преподаватель: {teacher}")
    print(f"Аудитория: {room}")
else:
    print("Урок не найден")
# print(data)
