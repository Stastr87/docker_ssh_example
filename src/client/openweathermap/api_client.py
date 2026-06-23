import json

import requests

from src.env.const import API_KEY, BASE_URL


def get_weather(city):
    """
    Получение погоды для указанного города через OpenWeatherMap API
    """


    # Параметры запроса
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric',  # Для температуры в Цельсиях
        'lang': 'ru'  # Для описания на русском
    }

    try:
        # Отправка запроса к API
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()  # Проверка на ошибки HTTP

        # Парсинг JSON ответа
        data = response.json()

        # Извлечение нужной информации
        weather_desc = data['weather'][0]['description']
        temperature = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        # Вывод информации
        print("\n" + "=" * 50)
        print(f"🌤️  Погода в городе: {city.upper()}")
        print("=" * 50)
        print(f"📝 Описание: {weather_desc.capitalize()}")
        print(f"🌡️  Температура: {temperature:.1f}°C")
        print(f"🌡️  Ощущается как: {feels_like:.1f}°C")
        print(f"💧 Влажность: {humidity}%")
        print(f"💨 Ветер: {wind_speed} м/с")
        print("=" * 50 + "\n")

    except requests.exceptions.RequestException as e:
        print(f"❌ Ошибка соединения: {e}")
        print("Проверьте подключение к интернету.")

    except KeyError as e:
        print(f"❌ Город '{city}' не найден.")
        print("Проверьте правильность написания названия города.")

    except json.JSONDecodeError:
        print("❌ Ошибка обработки данных от сервера.")

    except Exception as e:
        print(f"❌ Непредвиденная ошибка: {e}")