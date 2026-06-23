from src.client.moc.moc_client import get_weather_simple
from src.client.openweathermap.api_client import get_weather


def main():
    """
    Главная функция приложения
    """
    print("\n" + "🌤️  ПРОГНОЗ ПОГОДЫ 🌤️".center(50))
    print("-" * 50)

    while True:
        # Запрос города у пользователя
        city = input("\n🏙️  Введите название города (или 'выход' для завершения): ").strip()

        # Проверка на выход
        if city.lower() in ['выход', 'exit', 'quit', 'q']:
            print("\n👋 До свидания!")
            break

        # Проверка на пустой ввод
        if not city:
            print("❌ Пожалуйста, введите название города.")
            continue

        # Получение погоды
        get_weather(city)


def demo_main():
    print("\n" + "🌤️  ПРОГНОЗ ПОГОДЫ (ДЕМО) 🌤️".center(50))
    print("-" * 50)

    while True:
        city = input("\n🏙️  Введите название города (или 'выход'): ").strip()

        if city.lower() in ['выход', 'exit', 'quit', 'q']:
            print("\n👋 До свидания!")
            break

        if not city:
            print("❌ Пожалуйста, введите название города.")
            continue

        get_weather_simple(city)