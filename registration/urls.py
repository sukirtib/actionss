from django.urls import path, include
from . import views

app_name = 'registration'

urlpatterns = [
    path('', views.registration_form, name='form'),
    path('api/', include('testjwt.urls'))
]
