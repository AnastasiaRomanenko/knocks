from django.shortcuts import render, redirect
from django.db import transaction
from src.cms.models import Movie, Gallery, Image
from datetime import date
from ..forms import ImageFormSet, MovieForm, SEOForm


def movies(request):
    today = date.today()
    current_movies = Movie.objects.filter(release_date__lte=today).order_by('-release_date')
    future_movies = Movie.objects.filter(release_date__gt=today).order_by('release_date')
    return render(request, "cms/movie/list.html",
                  {"current_movies": current_movies, "future_movies": future_movies})


def create(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES, prefix="movie")
        form_seo = SEOForm(request.POST, request.FILES, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=Image.objects.none())

        if form.is_valid() and form_seo.is_valid() and formset.is_valid():
            with transaction.atomic():
                seo = form_seo.save()
                gallery = Gallery.objects.create()

                movie = form.save(commit=False)
                movie.gallery = gallery
                movie.seo = seo
                movie.save()

                for form in formset:
                    if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                    elif form.cleaned_data.get("image"):
                        img_obj = form.save(commit=False)
                        img_obj.gallery = movie.gallery
                        img_obj.save()
                formset.save()

                return redirect('cms:movies')
    else:
        form = MovieForm(prefix="movie")
        form_seo = SEOForm(prefix="seo")
        formset = ImageFormSet(queryset=Image.objects.none())

    return render(
        request,
        "cms/movie/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset,},
    )


def update(request, movie_id):
    movie = Movie.objects.get(id=movie_id)
    seo = movie.seo
    queryset = Image.objects.filter(gallery=movie.gallery)

    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES, instance=movie, prefix="movie")
        form_seo = SEOForm(request.POST, request.FILES, instance=seo, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=queryset)

        form_copy = MovieForm(request.POST, request.FILES, instance=movie, prefix="movie")
        form_seo_copy = SEOForm(request.POST, request.FILES, instance=seo, prefix="seo")
        formset_copy = ImageFormSet(request.POST, request.FILES, queryset=queryset)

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
                                img_obj.gallery = movie.gallery
                                img_obj.save()
                formset.save()
                print("also here")
                return redirect('cms:movies')
    else:
        form = MovieForm(instance=movie, prefix="movie")
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = ImageFormSet(queryset=queryset)

        form_copy = MovieForm(instance=movie, prefix="movie")
        form_seo_copy = SEOForm(instance=seo, prefix="seo")
        formset_copy = ImageFormSet(queryset=queryset)

    return render(
        request,
        "cms/movie/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset,
         "form_copy": form_copy, "form_seo_copy": form_seo_copy, "formset_copy": formset_copy,},
    )

def delete(request, movie_id):
    movie = Movie.objects.get(id=movie_id)
    seo = movie.seo
    if request.method == "POST":
        movie.delete()
        seo.delete()
    return redirect("cms:movies")