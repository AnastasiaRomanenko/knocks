from django.shortcuts import render, redirect
from src.cms.models import Hall, Gallery, Image, Cinema
from src.cms.forms import HallForm, SEOForm, ImageFormSet
from django.db import transaction


def create(request, cinema_id):
    cinema = Cinema.objects.get(id=cinema_id)
    if request.method == "POST":
        form = HallForm(request.POST, request.FILES, prefix="hall")
        form_seo = SEOForm(request.POST, request.FILES, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=Image.objects.none())
        if form.is_valid() and form_seo.is_valid() and formset.is_valid():
            with transaction.atomic():
                seo = form_seo.save()
                gallery = Gallery.objects.create()

                hall = form.save(commit=False)
                hall.cinema = cinema
                hall.gallery = gallery
                hall.seo = seo
                hall.save()

                for form in formset:
                    if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                    elif form.cleaned_data.get("image"):
                        img_obj = form.save(commit=False)
                        img_obj.gallery = hall.gallery
                        img_obj.save()
                formset.save()

                return redirect('cms:update_cinema', cinema_id=cinema_id)
    else:
        form = HallForm(prefix="hall")
        form_seo = SEOForm(prefix="seo")
        formset = ImageFormSet(queryset=Image.objects.none())

    return render(
        request,
        "cms/hall/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def update(request, cinema_id, hall_id):
    hall = Hall.objects.get(id=hall_id)
    seo = hall.seo
    queryset = Image.objects.filter(gallery=hall.gallery)
    if request.method == "POST":
        form = HallForm(request.POST, request.FILES, instance=hall, prefix="hall")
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
                                img_obj.gallery = hall.gallery
                                img_obj.save()
                formset.save()
                return redirect('cms:update_cinema', cinema_id=cinema_id)
    else:
        form = HallForm(instance=hall, prefix="hall")
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = ImageFormSet(queryset=queryset)

    return render(
        request,
        "cms/hall/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def delete(request, cinema_id, hall_id):
    hall = Hall.objects.get(id=hall_id)
    seo = hall.seo
    if request.method == "POST":
        hall.delete()
        seo.delete()
    return redirect('cms:update_cinema', cinema_id=cinema_id)
