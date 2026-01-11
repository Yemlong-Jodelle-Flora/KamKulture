from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'tourism/index.html')

def history(request):
    return render(request, 'tourism/about.html')

def meals(request):
    return render(request, 'tourism/room.html')

def sites(request):
    return render(request, 'tourism/service.html')

def chatbot(request):
    return render(request, 'tourism/chatbot.html')
def bamenda(request):
    return render(request, 'tourism/bamenda.html')