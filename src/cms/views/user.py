from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import render, redirect
from src.user.models import User
from src.cms.forms import UserForm


def users(request):
    print("DONE")
    if request.method == "GET":
        all_users = User.objects.filter(is_staff=False)
        return render(request, 'cms/users/list.html', {'data': all_users})
    return JsonResponse({'message':'error'})

def update(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == "POST":
        form = UserForm(request.POST, request.FILES, instance=user, prefix="user")

        if form.is_valid():
            with transaction.atomic():
                form.save()
                return redirect('cms:users')
        else:
            print(form.errors)
    else:
        form = UserForm(instance=user, prefix="user")

    return render(
        request,
        "cms/users/form.html",
        {"form": form,},
    )


def delete(request, user_id):
    user = User.objects.get(id=user_id)
    if request.method == "POST":
        user.delete()
    return redirect('cms:users')