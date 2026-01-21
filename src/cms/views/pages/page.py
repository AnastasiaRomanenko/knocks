from django.db import transaction
from django.shortcuts import render, redirect
from src.cms.models import Gallery, Image, Page
from src.cms.forms import ImageFormSet, SEOForm, PageForm


def create(request):
    if request.method == "POST":
        form = PageForm(request.POST, request.FILES, prefix="page")
        form_seo = SEOForm(request.POST, request.FILES, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=Image.objects.none())
        if form.is_valid() and form_seo.is_valid() and formset.is_valid():
            with transaction.atomic():
                seo = form_seo.save()
                gallery = Gallery.objects.create()

                page = form.save(commit=False)
                page.gallery = gallery
                page.seo = seo
                page.save()

                for form in formset:
                    if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                    elif form.cleaned_data.get("image"):
                        img_obj = form.save(commit=False)
                        img_obj.gallery = page.gallery
                        img_obj.save()
                formset.save()
                return redirect('cms:pages')
    else:
        form = PageForm(prefix="page")
        form_seo = SEOForm(prefix="seo")
        formset = ImageFormSet(queryset=Image.objects.none())

    return render(
        request,
        "cms/pages/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def update(request, page_id):
    page = Page.objects.get(id=page_id)
    seo = page.seo
    queryset = Image.objects.filter(gallery=page.gallery)

    if request.method == "POST":
        form = PageForm(request.POST, request.FILES, instance=page, prefix="page")
        form_seo = SEOForm(request.POST, request.FILES, instance=seo, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=queryset)

        if form.is_valid() and form_seo.is_valid() and formset.is_valid():

            with transaction.atomic():
                form.save()
                form_seo.save()

                for form in formset:
                    if form.cleaned_data:
                        if form.cleaned_data.get("DELETE") and form.instance.pk:
                                form.instance.delete()
                        elif form.cleaned_data.get("image"):
                                img_obj = form.save(commit=False)
                                img_obj.gallery = page.gallery
                                img_obj.save()
                formset.save()
                return redirect('cms:pages')
    else:
        form = PageForm(instance=page, prefix="page")
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = ImageFormSet(queryset=queryset)

    return render(
        request,
        "cms/pages/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def delete(request, page_id):
    page = Page.objects.get(id=page_id)
    seo = page.seo
    if request.method == "POST":
        page.delete()
        seo.delete()
    return redirect('cms:pages')