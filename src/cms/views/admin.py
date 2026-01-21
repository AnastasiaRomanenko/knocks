from django.http import JsonResponse
from django.shortcuts import render
from src.user.models import User
from src.cms.models import Movie, Cinema, Page, MainPage, PageContact
from src.main.models import Booking
from datetime import datetime, timedelta
import json

# Create your views here.

# admin.py
def statistics(request):
    users = User.objects.filter(is_staff=False)
    movies = Movie.objects.all()
    cinemas = Cinema.objects.all()
    main_page = MainPage.objects.all()
    pages = Page.objects.all()
    contact_page = PageContact.objects.all()
    total_pages = main_page.count() + pages.count() + contact_page.count()

    male = users.filter(sex="M")
    female = users.filter(sex="F")

    male_count = male.count()
    female_count = female.count()
    total_users = users.count()

    today = datetime.now().date()
    week_data = []

    for i in range(6, -1, -1):
        day = today - timedelta(days=i)

        day_bookings = Booking.objects.filter(
            timetable__date=day,
            is_free=False
        )

        booked = day_bookings.filter(book_or_buy='book').count()
        bought = day_bookings.filter(book_or_buy='buy').count()

        week_data.append({
            'date': day.strftime('%d.%m'),
            'day_name': day.strftime('%a'),
            'booked': booked,
            'bought': bought,
            'total': booked + bought
        })

    return render(request, 'cms/index.html', {
        'users': total_users,
        'male': male_count,
        'female': female_count,
        'movies': movies.count(),
        'cinemas': cinemas.count(),
        'pages': total_pages,
        'week_data': week_data,
    })


def dashboard_stats_api(request):
    users = User.objects.filter(is_staff=False)
    movies = Movie.objects.all()
    cinemas = Cinema.objects.all()
    main_page = MainPage.objects.all()
    pages = Page.objects.all()
    contact_page = PageContact.objects.all()
    total_pages = main_page.count() + pages.count() + contact_page.count()

    male = users.filter(sex="M")
    female = users.filter(sex="F")

    male_count = male.count()
    female_count = female.count()
    total_users = users.count()

    today = datetime.now().date()
    week_data = []

    for i in range(6, -1, -1):
        day = today - timedelta(days=i)

        day_bookings = Booking.objects.filter(
            timetable__date=day,
            is_free=False
        )

        booked = day_bookings.filter(book_or_buy='book').count()
        bought = day_bookings.filter(book_or_buy='buy').count()

        week_data.append({
            'date': day.strftime('%d.%m'),
            'day_name': day.strftime('%a'),
            'booked': booked,
            'bought': bought,
            'total': booked + bought
        })

    return JsonResponse({
        'users': total_users,
        'male': male_count,
        'female': female_count,
        'movies': movies.count(),
        'cinemas': cinemas.count(),
        'pages': total_pages,
        'week_data': week_data,
    })