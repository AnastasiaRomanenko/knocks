# views.py
from celery.result import AsyncResult
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db import transaction

from django.views.decorators.http import require_http_methods
from src.cms.models import EmailTemplate
from src.cms.forms import EmailTemplateForm
from src.cms.tasks import send_bulk_emails
from src.user.models import User

import json

def email(request):
    templates = EmailTemplate.objects.all()
    if request.method == "POST":
        selected_ids = request.POST.getlist('selected_users')
        print("Selected ids: ", selected_ids)
        selected_users = User.objects.filter(id__in=selected_ids)
        print("Selected users: ", selected_users)
        total_recipients = len(selected_users)
        return render(request, 'cms/email/form.html', {
            'templates': templates,
            'status': 'pending',
            'selected_users': selected_users,
            'total_recipients': total_recipients,
        })

    return render(request, 'cms/email/form.html', {
        'templates': templates,
        'status': 'pending',
    })


def select_users(request):
    all_users = User.objects.filter(is_staff=False)
    return render(request, 'cms/email/select_users.html', {"data": all_users})

@require_http_methods(["POST"])
def start_email_campaign(request):
    data = json.loads(request.body)

    template_id = data.get("template_id")
    recipient_type = data.get("recipient_type")
    selected_users = data.get("selected_users", [])

    print("Template ID:", template_id)
    print("Recipient type:", recipient_type)
    print("Selected users:", selected_users)

    if not template_id or not recipient_type:
        return JsonResponse(
            {"error": "template_id and recipient_type are required"},
            status=400
        )

    task = send_bulk_emails.delay(
        template_id,
        recipient_type,
        selected_users
    )

    return JsonResponse({
        "status": "started",
        "task_id": task.id
    })


def email_progress(request, task_id):
    result = AsyncResult(task_id)

    if result.state == "PROGRESS":
        return JsonResponse({
            "status": "in_progress",
            "progress": result.info.get("progress", 0),
            "total": result.info.get("total", 0),
            "sent": result.info.get("sent", 0),
            "failed": result.info.get("failed", 0),
        })

    if result.state == "SUCCESS":
        return JsonResponse({
            "status": "completed",
            "progress": 100,
            "sent": result.result.get("sent", 0),
            "failed": result.result.get("failed", 0),
            "total": result.result.get("total", 0),
        })

    return JsonResponse({"status": result.state})


def create_template(request):
    if request.method == "POST":
        form = EmailTemplateForm(request.POST, request.FILES, prefix="email")

        if form.is_valid():
            with transaction.atomic():
                form.save()
                return redirect('cms:email')
    else:
        form = EmailTemplateForm(prefix="email")

    return render(
        request,
        "cms/email/template_form.html",
        {"form": form,},
    )


def update_template(request, template_id):
    template = EmailTemplate.objects.get(id=template_id)

    if request.method == "POST":
        form = EmailTemplateForm(request.POST, request.FILES, instance=template, prefix="template")

        if form.is_valid():

            with transaction.atomic():
                form.save()
                return redirect('cms:email')
    else:
        form = EmailTemplateForm(instance=template, prefix="template")

    return render(
        request,
        "cms/email/template_form.html",
        {"form": form},
    )


def delete_template(request, template_id):
    template = EmailTemplate.objects.get(id=template_id)
    if request.method == "POST":
        template.delete()
    return redirect('cms:email')
