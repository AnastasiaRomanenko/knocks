from django.shortcuts import render, redirect
from src.cms.models import MainPage
from src.cms.forms import MainPageForm, SEOForm
from django.db import transaction


def update(request):
    main_page = MainPage.objects.get(id=1)
    seo = main_page.seo

    if request.method == "POST":
        form = MainPageForm(request.POST, request.FILES, instance=main_page, prefix="main_page")
        form_seo = SEOForm(request.POST, request.FILES, instance=seo, prefix="seo")

        if form.is_valid() and form_seo.is_valid():

            with transaction.atomic():
                form.save()
                form_seo.save()

                return redirect('cms:pages')
        else:
            print(form.errors, form_seo.errors)
    else:
        form = MainPageForm(instance=main_page, prefix="main_page")
        form_seo = SEOForm(instance=seo, prefix="seo")

    return render(
        request,
        "cms/pages/main_page.html",
        {"form": form, "form_seo": form_seo},
    )