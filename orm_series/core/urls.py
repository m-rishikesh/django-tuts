from django.urls import path
from . import views
urlpatterns = [
    path('',views.rate,name="Forms"),
    path('order/',views.order,name="Orders"),
    path('restro/<int:pk>',views.restro_details,name="restro-details"),

]