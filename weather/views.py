from django.shortcuts import render


def index(request):
    if "POST" == request.method:
        city = request.POST.get("city")
    else:
        city = ""
    return render(request, "index.html", {"city": city})
