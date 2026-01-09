from django.contrib import admin
from django.urls import path
from web import views  # Importem la nostra app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
]
