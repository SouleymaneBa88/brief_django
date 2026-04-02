from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_trateurs,name='traiteur'),
    path('traiteur/<int:id>/', views.detail_traiteur, name='detail_traiteur'),
    path('Ajouter/', views.Contact_view, name='signup_traiteur'),
    # path('inscription/', views.SignupForm, name='singup'),
]
