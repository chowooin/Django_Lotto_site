# admin_console/urls.py
from django.urls import path
from . import views

app_name = "admin_console"
urlpatterns = [
    path("overview", views.overview, name="overview"),
    path("draw", views.draw, name="draw"),
    path("winners/<int:round_no>", views.winners, name="winners"),
    path("draw/auto/<int:round_no>", views.draw_auto, name="draw_auto"),
]
