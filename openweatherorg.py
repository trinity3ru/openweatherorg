import requests
import json
import config

 
def get_data():
    # Запрос погоды для Тольятти по координатам
    lat = 53.507715
    lon = 49.420361
    response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={config.API_KEY}&units=metric&lang=ru')

    return response.json()

def format_weather_data(weather_data):
    """Форматирует данные о погоде в Markdown для Telegram бота"""
    try:
        # Извлечение нужных данных
        city = weather_data['name']
        temp = weather_data['main']['temp']
        feels_like = weather_data['main']['feels_like']
        humidity = weather_data['main']['humidity']
        pressure = weather_data['main']['pressure']
        wind_speed = weather_data['wind']['speed']
        
        # Описание погоды
        description = weather_data['weather'][0]['description']
        
        # Формирование Markdown сообщения
        markdown_text = f"""
*Погода в {city}* 🌤️

🌡️ *Температура:* {temp}°C (ощущается как {feels_like}°C)
💧 *Влажность:* {humidity}%
🔽 *Давление:* {pressure} гПа
💨 *Ветер:* {wind_speed} м/с
📝 *Описание:* {description}
"""
        
        return markdown_text
    except KeyError as e:
        return f"Ошибка при обработке данных: отсутствует ключ {e}"

if __name__ == "__main__":
    data = get_data()
    print(format_weather_data(data))