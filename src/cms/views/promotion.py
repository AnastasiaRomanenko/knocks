from django.db import transaction
from django.shortcuts import render, redirect
from src.cms.models import NewsPromotions, Gallery, Image
from ..forms import ImageFormSet, NewsPromotionForm, SEOForm


def promotions(request):
    all_promotions = NewsPromotions.objects.filter(news_or_promotion="promotions")
    return render(request, 'cms/promotion/list.html', {'promotions': all_promotions})


def create(request):
    if request.method == "POST":
        form = NewsPromotionForm(request.POST, request.FILES, prefix="promotion")
        form_seo = SEOForm(request.POST, request.FILES, prefix="seo")
        formset = ImageFormSet(request.POST, request.FILES, queryset=Image.objects.none())
        if form.is_valid() and form_seo.is_valid() and formset.is_valid():
            with transaction.atomic():
                seo = form_seo.save()
                gallery = Gallery.objects.create()

                promotion = form.save(commit=False)
                promotion.news_or_promotion = "promotions"
                promotion.gallery = gallery
                promotion.seo = seo
                promotion.save()

                for form in formset:
                    if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                    elif form.cleaned_data.get("image"):
                        img_obj = form.save(commit=False)
                        img_obj.gallery = promotion.gallery
                        img_obj.save()
                formset.save()

                return redirect('cms:promotions')
    else:
        form = NewsPromotionForm(prefix="promotion")
        form_seo = SEOForm(prefix="seo")
        formset = ImageFormSet(queryset=Image.objects.none())

    return render(
        request,
        "cms/promotion/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def update(request, promotion_id):
    promotion = NewsPromotions.objects.get(id=promotion_id)
    seo = promotion.seo
    queryset = Image.objects.filter(gallery=promotion.gallery)

    if request.method == "POST":
        form = NewsPromotionForm(request.POST, request.FILES, instance=promotion, prefix="promotion")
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
                                img_obj.gallery = promotion.gallery
                                img_obj.save()
                formset.save()
                print("also here")
                return redirect('cms:promotions')
    else:
        form = NewsPromotionForm(instance=promotion, prefix="promotion")
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = ImageFormSet(queryset=queryset)

    return render(
        request,
        "cms/promotion/form.html",
        {"form": form, "form_seo": form_seo, "formset": formset},
    )


def delete(request, promotion_id):
    promotion = NewsPromotions.objects.get(id=promotion_id)
    seo = promotion.seo
    if request.method == "POST":
        promotion.delete()
        seo.delete()
    return redirect('cms:promotions')