from django.urls import path
from calci_app.views import display_calci,display_result

urlpatterns = [
    path('', display_calci, name='calculator'),
    path('result/', display_result, name='result'),
]