from django.urls import path

from kedarapp import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('contact', views.contact, name='contact'),
    path('appointment', views.appointment, name='appointment'),
    path('classes', views.classes, name='classes'),
    path('team', views.team, name='team'),
    path('testimonial', views.testimonial, name='testimonial'),
    path('call_to_action', views.call, name='call_to_action'),
    path('four',views.four, name='four'),
    path('facility', views.facility, name='facility'),
    path('contact', views.contact, name='contact'),


]