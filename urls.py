from django.urls import path
from . import views  # On importe les vues de l'application 'free'

urlpatterns = [
    path('', views.index),
    path('<int:id>/', views.details)
]