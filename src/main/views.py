from django.shortcuts import render
from src.cms.models import *
from datetime import date
from collections import defaultdict
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.views.decorators.http import require_http_methods
import json

from src.main.models import Timetable, Booking


# Create your views here.


def main(request):
    main_page = MainPage.objects.first()
    background_banner = BackgroundBanner.objects.first()
    top_banner = Banner.objects.filter(banner_type="top").first()
    top_speed = top_banner.speed * 1000
    top_content_first = Content.objects.filter(banner=top_banner.pk).order_by('-id').first()

    news_banner = Banner.objects.filter(banner_type="news_promotions").first()
    news_speed = news_banner.speed * 1000
    news_content_first = Content.objects.filter(banner=news_banner.pk).order_by('-id').first()

    today = date.today()
    current_movies = Movie.objects.filter(release_date__lte=today).order_by('-release_date')
    future_movies = Movie.objects.filter(release_date__gt=today).order_by('release_date')
    if top_content_first and news_content_first:
        top_content_rest = Content.objects.filter(banner=top_banner.pk).exclude(id=top_content_first.pk).order_by('-id')
        news_content_rest =Content.objects.filter(banner=news_banner.pk).order_by('-id')
        return render(
            request,
            "main/main_page/main_page.html",
            {"main_page": main_page,
            "top_content_first": top_content_first,
            "top_content_rest": top_content_rest,
            "top_speed": top_speed,
            "news_content_first": news_content_first,
            "news_content_rest": news_content_rest,
            "news_speed": news_speed,
            "background_banner": background_banner,
            "current_movies": current_movies,
            "future_movies": future_movies,},)
    else:
        return render(request,
            "main/main_page/main_page.html",
            {"top_speed": top_speed,
             "news_speed": news_speed,
             "background_banner": background_banner,
             "current_movies": current_movies,
             "future_movies": future_movies,},)

def poster(request):
    main_page = MainPage.objects.first()
    today = date.today()
    current_movies = Movie.objects.filter(release_date__lte=today).order_by('-release_date')
    return render(request,"main/poster/poster.html",{"main_page": main_page, "current_movies": current_movies},)

def soon(request):
    main_page = MainPage.objects.first()
    today = date.today()
    future_movies = Movie.objects.filter(release_date__gt=today).order_by('release_date')
    return render(request,"main/soon/soon.html",{"main_page": main_page, "future_movies": future_movies},)

def movie_card(request, movie_id):
    main_page = MainPage.objects.first()
    movie = Movie.objects.get(id=movie_id)
    timetables = (
        Timetable.objects
        .filter(movie_id=movie.pk)
        .order_by('date', 'time')
    )

    schedule = defaultdict(list)
    for t in timetables:
        schedule[t.date].append(t)

    print(schedule)
    return render(request,"main/poster/movie_card.html", {"main_page": main_page, "movie": movie, "schedule": schedule},)

def cinemas(request):
    main_page = MainPage.objects.first()
    all_cinemas = Cinema.objects.all()
    return render(request,"main/cinemas/list.html", {"main_page": main_page, "cinemas": all_cinemas,},)

def cinema_card(request, cinema_id):
    main_page = MainPage.objects.first()
    cinema = Cinema.objects.get(id=cinema_id)
    halls = Hall.objects.filter(cinema=cinema_id)
    timetables = Timetable.objects.filter(cinema=cinema_id).order_by('date', 'time')[:5]

    image_first = Image.objects.filter(gallery=cinema.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=cinema.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request,"main/cinemas/cinema.html", {
            "main_page": main_page,
            "cinema": cinema,
            "halls": halls,
            "content_first": image_first,
            "content_rest": images_rest,
            "timetables": timetables,},)
    else:
        return render(request,"main/cinemas/cinema.html", {"main_page": main_page, "cinema": cinema, "halls": halls, "timetables": timetables,},)

def hall_card(request, hall_id):
    main_page = MainPage.objects.first()
    hall = Hall.objects.get(id=hall_id)
    timetables = Timetable.objects.filter(hall=hall_id).order_by('date', 'time')[:5]

    image_first = Image.objects.filter(gallery=hall.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=hall.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request,"main/cinemas/hall.html", {
            "main_page": main_page,
            "hall": hall,
            "content_first": image_first,
            "content_rest": images_rest,
            "timetables": timetables,},)
    else:
        return render(request,"main/cinemas/hall.html", {"main_page": main_page, "hall": hall, "timetables": timetables},)

def news(request):
    main_page = MainPage.objects.first()
    all_news = NewsPromotions.objects.filter(news_or_promotion="news").order_by('-id')
    return render(request,"main/news/list.html", {"main_page": main_page, "news": all_news,},)

def promotions(request):
    main_page = MainPage.objects.first()
    all_promotions = NewsPromotions.objects.filter(news_or_promotion="promotions").order_by('-id')
    return render(request,"main/promotions/list.html", {"main_page": main_page, "promotions": all_promotions,},)

def new_card(request, new_id):
    main_page = MainPage.objects.first()
    new = NewsPromotions.objects.get(id=new_id)
    image_first = Image.objects.filter(gallery=new.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=new.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request,"main/news/new.html", {
            "main_page": main_page,
            "new": new,
            "content_first": image_first,
            "content_rest": images_rest,},)
    else:
        return render(request,"main/news/new.html", {"main_page": main_page, "new": new,},)

def promotion_card(request, promotion_id):
    main_page = MainPage.objects.first()
    promotion = NewsPromotions.objects.get(id=promotion_id)
    image_first = Image.objects.filter(gallery=promotion.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=promotion.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request,"main/promotions/promotion.html", {
            "main_page": main_page,
            "promotion": promotion,
            "content_first": image_first,
            "content_rest": images_rest,},)
    else:
        return render(request, "main/promotions/promotion.html", {"main_page": main_page, "promotion": promotion,},)

def about_cinema(request):
    main_page = MainPage.objects.first()
    page = Page.objects.first()
    image_first = Image.objects.filter(gallery=page.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=page.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request,"main/page/page.html", {"main_page": main_page, "page": page, "content_first": image_first, "content_rest": images_rest,},)
    else:
        return render(request,"main/page/page.html", {"main_page": main_page, "page": page,},)

def cafe(request):
    main_page = MainPage.objects.first()
    page = Page.objects.get(id=2)
    image_first = Image.objects.filter(gallery=page.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=page.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request, "main/page/page.html",{"main_page": main_page, "page": page, "content_first": image_first, "content_rest": images_rest, }, )
    else:
        return render(request, "main/page/page.html", {"main_page": main_page, "page": page, }, )

def vip_hall(request):
    main_page = MainPage.objects.first()
    page = Page.objects.get(id=3)
    main_page = MainPage.objects.first()
    image_first = Image.objects.filter(gallery=page.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=page.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request, "main/page/page.html",{"main_page": main_page, "page": page, "content_first": image_first, "content_rest": images_rest, }, )
    else:
        return render(request, "main/page/page.html", {"main_page": main_page, "page": page, }, )

def ads(request):
    main_page = MainPage.objects.first()
    page = Page.objects.get(id=4)
    image_first = Image.objects.filter(gallery=page.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=page.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request, "main/page/page.html",{"main_page": main_page, "page": page, "content_first": image_first, "content_rest": images_rest, }, )
    else:
        return render(request, "main/page/page.html", {"main_page": main_page, "page": page, }, )

def child_room(request):
    main_page = MainPage.objects.first()
    page = Page.objects.get(id=5)
    image_first = Image.objects.filter(gallery=page.gallery).order_by('-id').first()
    if image_first:
        images_rest = Image.objects.filter(gallery=page.gallery).exclude(id=image_first.pk).order_by('-id')
        return render(request, "main/page/page.html",{"main_page": main_page, "page": page, "content_first": image_first, "content_rest": images_rest, }, )
    else:
        return render(request, "main/page/page.html", {"main_page": main_page, "page": page, }, )

def contacts(request):
    main_page = MainPage.objects.first()
    all_contacts = PageContact.objects.all().order_by('-id')
    return render(request,"main/page/contacts.html", {"main_page": main_page, "contacts": all_contacts,},)


def timetable(request):
    cinema_id = request.GET.get("cinema")
    hall_id = request.GET.get("hall")
    movie_id = request.GET.get("movie")
    session_date = request.GET.get("date")
    movie_type = request.GET.get("movie_type")
    print(cinema_id, hall_id, movie_id, session_date, movie_type)
    movies = Movie.objects.all()
    cinemas_obj = Cinema.objects.all()
    timetables = Timetable.objects.all().order_by("date", "time")

    if hall_id:
        timetables = timetables.filter(hall_id=hall_id)

    if cinema_id:
        timetables = timetables.filter(cinema_id=cinema_id)

    if movie_id:
        timetables = timetables.filter(movie_id=movie_id)

    if session_date:
        timetables = timetables.filter(date=session_date)

    if movie_type == "2d":
        timetables = timetables.filter(movie__is_2d=True)
    elif movie_type == "3d":
        timetables = timetables.filter(movie__is_3d=True)
    elif movie_type == "imax":
        timetables = timetables.filter(movie__is_imax=True)

    halls = Hall.objects.filter(cinema_id=cinema_id) if cinema_id else Hall.objects.all()

    context = {
        "timetables": timetables,
        "cinemas": cinemas_obj,
        "halls": halls,
        "movies": movies,
        "selected": request.GET,
        "today": date.today(),
        "selected_cinema_id": cinema_id,
    }

    return render(request, "main/timetable/timetable.html", context)

@login_required(login_url="/login")
def booking(request, timetable_id):
    timetable_obj = Timetable.objects.get(id=timetable_id)
    bookings = Booking.objects.filter(timetable=timetable_obj)

    seat_matrix = []
    for row in range(1, 9):  # 10 rows
        row_seats = []
        for col in range(1, 9):  # 10 columns
            booking_obj = bookings.filter(row=row, column=col).first()
            if booking_obj and not booking_obj.is_free:
                row_seats.append('taken')
            else:
                row_seats.append('free')
        seat_matrix.append(row_seats)

    context = {
        'timetable': timetable_obj,
        'movies': bookings,
        'seat_matrix': seat_matrix,
        'booking_price': 3,  # UAH
    }

    return render(request, 'main/booking/booking.html', context)


@login_required
@require_http_methods(["GET"])
def get_seats_status(request, timetable_id):
    timetable_obj = Timetable.objects.get(id=timetable_id)
    bookings = Booking.objects.filter(timetable=timetable_obj, is_free=False)

    # Create a list of taken seats
    taken_seats = []
    for booking_obj in bookings:
        taken_seats.append({
            'row': booking_obj.row,
            'column': booking_obj.column
        })

    return JsonResponse({
        'taken_seats': taken_seats
    })


@login_required
@require_http_methods(["POST"])
def create_booking(request, timetable_id):
    try:
        timetable_obj = Timetable.objects.get(id=timetable_id)
        data = json.loads(request.body)

        seats = data.get('seats', [])
        action = data.get('action', 'book')  # 'book' or 'buy'

        if not seats:
            return JsonResponse({'error': 'No seats selected'}, status=400)

        with transaction.atomic():
            created_bookings = []
            total_price = 0

            for seat in seats:
                row = seat['row']
                column = seat['column']

                # Check if seat is already taken
                existing = Booking.objects.filter(
                    timetable=timetable_obj,
                    row=row,
                    column=column,
                    is_free=False
                ).exists()

                if existing:
                    return JsonResponse({
                        'error': f'Seat {row}-{column} is already taken'
                    }, status=400)

                if action == 'book':
                    price = 3  # booking_price
                else:  # buy
                    price = timetable_obj.ticket_price

                total_price += price

                # Create booking
                booking_obj = Booking.objects.create(
                    timetable=timetable_obj,
                    user=request.user,
                    row=row,
                    column=column,
                    booking_price=3,
                    is_free=False,
                    book_or_buy=action
                )

                created_bookings.append({
                    'id': booking_obj.pk,
                    'row': booking_obj.row,
                    'column': booking_obj.column
                })

            return JsonResponse({
                'success': True,
                'bookings': created_bookings,
                'total_price': total_price,
                'message': f'Successfully {"booked" if action == "book" else "purchased"} {len(seats)} seat(s)'
            })

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)



