from django.urls import path
from . import views

app_name = "tickets"
urlpatterns = [
    path("ping", views.ping, name="ping"),
    path("new", views.new_ticket, name="new"),
    path("create", views.create_ticket, name="create"),
    path("mine", views.my_tickets, name="my_tickets"),
    path("results/<int:round_no>", views.result_round, name="result_round"),
]
