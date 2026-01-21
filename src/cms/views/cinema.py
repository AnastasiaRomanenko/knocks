from django.shortcuts import render, redirect
from src.cms.models import Cinema, SeoBlock, Gallery, Hall, Image
from ..forms import CinemaForm, SEOForm, ImageFormSet
from django.db import transaction


def cinemas(request):
    all_cinemas = Cinema.objects.all()
    return render(request, 'cms/cinema/list.html', {'cinemas': all_cinemas})


def create(request):
    if request.method == "POST":
        form = CinemaForm(request.POST, request.FILES, prefix="cinema")
        form_seo = SEOForm(request.POST, request.FILES, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=Image.objects.none())
        if form.is_valid() and form_seo.is_valid() and formset.is_valid():
            with transaction.atomic():
                seo = form_seo.save()
                gallery = Gallery.objects.create()

                cinema = form.save(commit=False)
                cinema.gallery = gallery
                cinema.seo = seo
                cinema.save()

                for form in formset:
                    if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                    elif form.cleaned_data.get("image"):
                        img_obj = form.save(commit=False)
                        img_obj.gallery = cinema.gallery
                        img_obj.save()
                formset.save()

                return redirect('cms:cinemas')
    else:
        form = CinemaForm(prefix="cinema")
        form_seo = SEOForm(prefix="seo")
        formset = ImageFormSet(queryset=Image.objects.none())

    return render(
        request,
        "cms/cinema/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def update(request, cinema_id):
    cinema = Cinema.objects.get(id=cinema_id)
    seo = cinema.seo
    queryset = Image.objects.filter(gallery=cinema.gallery)
    halls = Hall.objects.filter(cinema=cinema).order_by("id")
    if request.method == "POST":
        form = CinemaForm(request.POST, request.FILES, instance=cinema, prefix="cinema")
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
                                img_obj.gallery = cinema.gallery
                                img_obj.save()
                formset.save()
                return redirect('cms:cinemas')
    else:
        form = CinemaForm(instance=cinema, prefix="cinema")
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = ImageFormSet(queryset=queryset)

    return render(
        request,
        "cms/cinema/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset, "halls": halls},
    )


def delete(request, cinema_id):
    cinema = Cinema.objects.get(id=cinema_id)
    seo = cinema.seo
    if request.method == "POST":
        cinema.delete()
        seo.delete()
    return redirect('cms:cinemas')



