from django.urls import path
from django.shortcuts import render

def home_view(request):
    from django.conf import settings
    return render(request, 'home.html', {'greeting': getattr(settings, 'APP_GREETING', '')})

urlpatterns = [
    path('', home_view, name='home'),
]
