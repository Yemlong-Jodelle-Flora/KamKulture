from django.urls import path
from . import views

app_name = 'tourism'

urlpatterns = [
    path('', views.index, name='index'),
    path('history', views.history, name='history'),
    path('sites', views.sites, name='sites'),
    path('meals', views.meals, name='meals'),
    path('chatbot', views.chatbot, name='chatbot'),
    path('bamenda', views.bamenda, name='bamenda'),
]