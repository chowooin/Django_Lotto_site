from django.http import HttpResponse

def ping(request):
    return HttpResponse("tickets ok")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Ticket, Draw
from .forms import PurchaseForm

@login_required
def new_ticket(request):
    return render(request, "tickets/new_ticket.html", {"form": PurchaseForm()})

@login_required
def create_ticket(request):
    if request.method != "POST":
        return redirect("tickets:new")
    form = PurchaseForm(request.POST)
    if form.is_valid():
        Ticket.objects.create(
            user=request.user,
            round_no=form.cleaned_data["round_no"],
            numbers=form.cleaned_data["numbers"],
            purchase_type=("MANUAL" if form.cleaned_data["mode"]=="manual" else "AUTO"),
            price=1000,
        )
        return redirect("tickets:my_tickets")
    return render(request, "tickets/new_ticket.html", {"form": form})

@login_required
def my_tickets(request):
    qs = Ticket.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "tickets/my_tickets.html", {"tickets": qs})

@login_required
def result_round(request, round_no):
    draw = get_object_or_404(Draw, round_no=round_no)
    my = Ticket.objects.filter(user=request.user, round_no=round_no)
    rows = [{"ticket": t, "rank": t.match_result(draw)} for t in my]
    return render(request, "tickets/result_round.html", {"draw": draw, "rows": rows})
