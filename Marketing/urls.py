from django.urls import path
from Marketing import views

urlpatterns = [
    path('',views.index,name='index'),
    path('portfolio/',views.portfolio,name='portfolio'),
    path('services/',views.services,name='services'),
    path('starterpage/',views.start,name='start'),
]