import requests
from bs4 import BeautifulSoup
from googletrans import Translator

# Создаём функцию, которая будет получать информацию
def get_english_words():
    url = "https://randomword.com/"
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, "html.parser")
        word_en = soup.find("div", id="random_word").text.strip()
        word_def_en = soup.find("div", id="random_word_definition").text.strip()
        translator = Translator()

        return {
            "word_en": word_en,
            "word_def_en": word_def_en,
            "word_ru": translator.translate(word_en, "ru").text,
            "word_def_ru": translator.translate(word_def_en, "ru").text
        }
    except:
        return None

# Создаём функцию, которая будет делать саму игру
def word_game():
    print("Добро пожаловать в игру")
    while True:
        word_dict = get_english_words()

        if word_dict is None:
            play_again = input("Произошла ошибка. Попробуем еще раз д/н? ")
            if play_again.lower() != "д":
                print("Игра окончена!")
                break

        word_en = word_dict.get("word_en")
        word_def_en = word_dict.get("word_def_en")
        word_ru = word_dict.get("word_ru")
        word_def_ru = word_dict.get("word_def_ru")

        # Начинаем игру
        print(f"Значение слова - {word_def_ru} ({word_def_en})")
        user = input("Что это за слово? ")
        if user == word_en or user == word_ru:
            print("Всё верно!")
        else:
            print(f"Ответ неверный, было загадано это слово - {word_ru} ({word_en})")

        # Создаём возможность закончить игру
        play_again = input("Хотите сыграть ещё раз д/н? ")
        if play_again.lower() != "д":
            print("Спасибо за игру!")
            break

        print()

word_game()