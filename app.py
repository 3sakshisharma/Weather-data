
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Replace with your OpenWeatherMap API key
API_KEY = "37b5fe4e2679a197f31a862cdcb037cb"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_weather', methods=['POST'])
def get_weather():
    city = request.form.get('city')
    language = request.form.get('language', 'en')

    if not city:
        return jsonify({'error': 'City name is required!'})

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang={language}"
    
    try:
        response = requests.get(url)
        data = response.json()

        if data.get('cod') != 200:
            return jsonify({'error': data.get('message', 'City not found!')})

        weather_info = {
            'city': data['name'],
            'country': data['sys']['country'],
            'description': data['weather'][0]['description'].capitalize(),
            'temperature': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'humidity': data['main']['humidity'],
            'wind_speed': data['wind']['speed'],
            'icon': data['weather'][0]['icon']
        }

        return jsonify(weather_info)

    except Exception as e:
        return jsonify({'error': 'Something went wrong!'})

if __name__ == '__main__':
    app.run(debug=True)
