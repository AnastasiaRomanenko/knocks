from django.db import transaction
from django.shortcuts import render, redirect
from src.cms.models import NewsPromotions, Gallery, Image
from src.cms.forms import ImageFormSet, NewsPromotionForm, SEOForm


def news(request):
    all_news = NewsPromotions.objects.filter(news_or_promotion="news")
    return render(request, 'cms/news/list.html', {'news': all_news})


def create(request):
    if request.method == "POST":
        form = NewsPromotionForm(request.POST, request.FILES, prefix="news")
        form_seo = SEOForm(request.POST, request.FILES, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=Image.objects.none())
        if form.is_valid() and form_seo.is_valid() and formset.is_valid():
            with transaction.atomic():
                seo = form_seo.save()
                gallery = Gallery.objects.create()

                new = form.save(commit=False)
                new.news_or_promotion = "news"
                new.gallery = gallery
                new.seo = seo
                new.save()

                for form in formset:
                    if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                    elif form.cleaned_data.get("image"):
                        img_obj = form.save(commit=False)
                        img_obj.gallery = new.gallery
                        img_obj.save()
                formset.save()
                return redirect('cms:news')
    else:
        form = NewsPromotionForm(prefix="news")
        form_seo = SEOForm(prefix="seo")
        formset = ImageFormSet(queryset=Image.objects.none())

    return render(
        request,
        "cms/news/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def update(request, news_id):
    new = NewsPromotions.objects.get(id=news_id)
    seo = new.seo
    queryset = Image.objects.filter(gallery=new.gallery)

    if request.method == "POST":
        form = NewsPromotionForm(request.POST, request.FILES, instance=new, prefix="news")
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
                                img_obj.gallery = new.gallery
                                img_obj.save()
                formset.save()
                return redirect('cms:news')
    else:
        form = NewsPromotionForm(instance=new, prefix="news")
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = ImageFormSet(queryset=queryset)

    return render(
        request,
        "cms/news/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def delete(request, news_id):
    new = NewsPromotions.objects.get(id=news_id)
    seo = new.seo
    if request.method == "POST":
        new.delete()
        seo.delete()
    return redirect('cms:news')