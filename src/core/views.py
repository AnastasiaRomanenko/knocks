from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from ..cms.models import NewsPromotions, SeoBlock, Gallery

def create_news(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        main_picture = request.FILES.get("main_picture")
        url = request.POST.get("url")
        status = request.POST.get("status") == "True"
        news_or_promotion = request.POST.get("news_or_promotion")
        seo_id = request.POST.get("seo")
        gallery_id = request.POST.get("gallery")

        seo = SeoBlock.objects.get(id=seo_id) if seo_id else None
        gallery = Gallery.objects.get(id=gallery_id) if gallery_id else None

        NewsPromotions.objects.create(
            title=title,
            description=description,
            main_picture=main_picture,
            url=url,
            status=status,
            news_or_promotion=news_or_promotion,
            seo=seo,
            gallery=gallery
        )
        return redirect('admin_dashboard')

    seo_blocks = SeoBlock.objects.all()
    galleries = Gallery.objects.all()
    return render(request, "adminlte/news.html", {
        "seo_blocks": seo_blocks,
        "galleries": galleries
    })