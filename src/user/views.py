from src.user.models import User
from django.db import transaction
from django.shortcuts import render, redirect
from src.cms.forms import UserForm
# Create your views here.
from django.http import HttpResponse

def account(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == "POST":
        form = UserForm(request.POST, instance=user, prefix="user")

        if form.is_valid():
            with transaction.atomic():
                form.save()
                return redirect('main:main_page')
    else:
        form = UserForm(instance=user, prefix="user")

    return render(
        request,
        "user/form.html",
        {"form": form},
    )