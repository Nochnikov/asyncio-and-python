from django.urls import path

from async_api import views

urlpatterns = [
    path('', view=views.requests_view, name='requests_view'),
]