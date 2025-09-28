from django.contrib import admin
from django.urls import path
from .views import *
urlpatterns = [
    path('',home),
    path('service/',service),
    path('service/staff',staff_s),
    path('service/booking/',book_ing),
    path('service/booking/confirmation.html',confirmation)

]