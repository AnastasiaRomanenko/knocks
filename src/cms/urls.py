from django.urls import path

from src.cms.views import admin, cinema, hall, news, promotion, movie, user, email, banner
from src.cms.views.pages import list, main_page, page, contact_page

app_name = "cms"

urlpatterns = [
    path("admin/", admin.statistics, name="statistics"),
    path('api/dashboard-stats/', admin.dashboard_stats_api, name='dashboard_stats_api'),

    path("cinemas/", cinema.cinemas, name="cinemas"),
    path("cinemas/create/", cinema.create, name="create_cinema"),
    path("cinemas/update/<int:cinema_id>/", cinema.update, name='update_cinema'),
    path("cinemas/delete/<int:cinema_id>/", cinema.delete, name='delete_cinema'),

    path("cinemas/update/<int:cinema_id>/create_hall/", hall.create, name='create_hall'),
    path("cinemas/update/<int:cinema_id>/update_hall/<int:hall_id>", hall.update, name='update_hall'),
    path("cinemas/update/<int:cinema_id>/delete_hall/<int:hall_id>", hall.delete, name='delete_hall'),

    path("news/", news.news, name="news"),
    path("news/create/", news.create, name="create_news"),
    path("news/update/<int:news_id>/", news.update, name='update_news'),
    path("news/delete/<int:news_id>/", news.delete, name='delete_news'),

    path("promotions/", promotion.promotions, name="promotions"),
    path("promotions/create/", promotion.create, name="create_promotion"),
    path("promotions/update/<int:promotion_id>/", promotion.update, name='update_promotion'),
    path("promotions/delete/<int:promotion_id>/", promotion.delete, name='delete_promotion'),

    path("movies/", movie.movies, name="movies"),
    path("movies/create/", movie.create, name="create_movie"),
    path("movies/update/<int:movie_id>/", movie.update, name="update_movie"),
    path("movies/delete/<int:movie_id>/", movie.delete, name="delete_movie"),

    path("pages/", list.pages, name="pages"),
    path("pages/main_page/", main_page.update, name="update_main_page"),
    path("pages/contact_page/", contact_page.update, name="update_contact_page"),

    path("pages/create/", page.create, name="create_page"),
    path("pages/update/<int:page_id>/", page.update, name="update_page"),
    path("pages/delete/<int:page_id>/", page.delete, name="delete_page"),

    path("banners/", banner.banners, name="banner"),

    path("users/", user.users, name="users"),
    path("users/update/<int:user_id>/", user.update, name="update_user"),
    path("users/delete/<int:user_id>/", user.delete, name="delete_user"),

    # Email campaign URLs
    path('email/', email.email, name='email'),
    path('email/select_users/', email.select_users, name='select_users'),
    path('email/start/', email.start_email_campaign, name='start_email_campaign'),
    path("email/progress/<str:task_id>/", email.email_progress),

    path('email/create/', email.create_template, name='create_template'),
    path('email/update/<int:template_id>/', email.update_template, name='update_template'),
    path('email/delete/<int:template_id>/', email.delete_template, name='delete_template'),
]