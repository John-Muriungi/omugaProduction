from django.shortcuts import render

# Create your views here.


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def corporateandevents(request):
    return render(request, 'corporateandevents.html')


def gallery(request):
    return render(request, 'gallery.html')


def index(request):
    return render(request, 'index.html')


def portraiture(request):
    return render(request, 'portraiture.html')


def services(request):
    return render(request, 'services.html')


def spotsnature(request):
    return render(request, 'spotsnature.html')
