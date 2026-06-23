import random


def get_weather_simple(city):
    """
    Простая версия с случайными данными (только для демонстрации)
    """
    # Генерация случайных погодных данных
    temp = round(random.uniform(-10, 35), 1)
    feels_like = round(temp + random.uniform(-3, 3), 1)
    humidity = random.randint(30, 90)
    wind = round(random.uniform(0, 15), 1)

    weather_types = ['ясно', 'облачно', 'дождь', 'снег', 'туман', 'гроза']
    weather = random.choice(weather_types)

    print("\n" + "=" * 50)
    print(f"🌤️  Погода в городе: {city.upper()}")
    print("=" * 50)
    print(f"📝 Описание: {weather}")
    print(f"🌡️  Температура: {temp}°C")
    print(f"🌡️  Ощущается как: {feels_like}°C")
    print(f"💧 Влажность: {humidity}%")
    print(f"💨 Ветер: {wind} м/с")
    print("=" * 50 + "\n")
