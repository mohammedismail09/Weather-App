from django.shortcuts import render
import requests
from django.conf import settings

# Create your views here.

API_KEY = settings.WEATHER_API_KEY

def home(request):
	weather_data = None

	if request.method == 'POST':
		city = request.POST.get('city')

		url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
		response = requests.get(url)

		if response.status_code == 200:
			data = response.json()

			weather_data = {
				'city': city,
				'temperature': data['main']['temp'],
				'description': data['weather'][0]['description'],
				'icon': data['weather'][0]['icon'],
			}
		else:
			weather_data = {'error': 'City not found'}

	return render(request, 'index.html', {'weather': weather_data})