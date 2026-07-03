from django.shortcuts import render
from .services import get_weather

def index(request):
    weather_data = None
    if request.method == 'POST':
        city = request.POST.get('city')
        weather_data = get_weather(city)
        
    return render(request, 'weather/index.html', {'weather': weather_data})