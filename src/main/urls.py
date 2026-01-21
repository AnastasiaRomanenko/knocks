from django.urls import path

from . import views


app_name = "main"

urlpatterns = [
    path("main_page/", views.main, name="main_page"),
    path("poster/", views.poster, name="poster"),
    path("movie_card/<int:movie_id>/", views.movie_card, name="movie_card"),
    path("soon/", views.soon, name="soon"),

    path("cinemas/", views.cinemas, name="cinemas"),
    path("cinema_card/<int:cinema_id>/", views.cinema_card, name="cinema_card"),
    path("hall_card/<int:hall_id>/", views.hall_card, name="hall_card"),

    path("news/", views.news, name="news"),
    path("new_card/<int:new_id>/", views.new_card, name="new_card"),

    path("promotions/", views.promotions, name="promotions"),
    path("promotion_card/<int:promotion_id>/", views.promotion_card, name="promotion_card"),

    path("about_cinema/", views.about_cinema, name="about_cinema"),
    path("cafe/", views.cafe, name="cafe"),
    path("vip_hall/", views.vip_hall, name="vip_hall"),
    path("ads/", views.ads, name="ads"),
    path("child_room/", views.child_room, name="child_room"),
    path("contacts/", views.contacts, name="contacts"),

    path("timetable/", views.timetable, name="timetable"),

    path('booking/<int:timetable_id>/', views.booking, name='booking'),
    path('booking/<int:timetable_id>/seats-status/', views.get_seats_status, name='seats_status'),
    path('booking/<int:timetable_id>/create/', views.create_booking, name='create_booking'),

]