from django.shortcuts import render
import requests

def whether(request):
    city = "Pune"
    url = f"http://api.weatherapi.com/v1/current.json?key=YOUR_API_KEY&q={city}"
    response = requests.get(url)
    data = response.json()

    template='whether/whether.html'
    context = {
        'city': city,
        'temperature': data['current']['temp_c'],
        'condition': data['current']['condition']['text']
    }
    return render(request,template,context)

