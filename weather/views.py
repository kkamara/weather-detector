from django.shortcuts import render
import json
import logging
import urllib.request
from django.conf import settings


logger = logging.getLogger(__name__)


def index(request):
    data = {}
    if "POST" == request.method:
        try:
            city = request.POST.get("city")
            res = urllib.request.urlopen(
                f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.OPENWEATHERMAP_KEY}"
            ).read()
            json_data = json.loads(res)
            data = {
                "city": city,
                "country_code": str(json_data["sys"]["country"]),
                "coordinate": f"{json_data['coord']['lon']}, {json_data['coord']['lat']}",
                "temp": f"{json_data['main']['temp']}k",
                "celcius": f"{'%.2f' % (json_data['main']['temp'] - 273.15)}°C",
                "pressure": str(json_data["main"]["pressure"]),
                "humidity": str(json_data["main"]["humidity"]),
            }
            data["farenheit"] = (
                f"{'%.2f' % ((float(data['celcius'].replace('°C', '')) * 9 / 5) + 32)}°F"
            )
        except Exception as e:
            data["error"] = "An error occurred while fetching the weather data."
            logger.exception("Weather API request failed: %s", e)

    return render(request, "index.html", {"data": data})
