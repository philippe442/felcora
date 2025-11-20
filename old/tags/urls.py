# tags/urls.py
from django.urls import path
from .views import read_tag, save_tag, save_tag_form

urlpatterns = [
    path('read/', read_tag, name='read_tag'),
    path('save/', save_tag, name='save_tag'),
    path('save/form/', save_tag_form, name='save_tag_form'),
]
