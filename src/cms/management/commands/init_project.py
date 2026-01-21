from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile

from datetime import datetime, timedelta, date, time
import random
import os
from src.cms.models import (
    Cinema, Hall, Movie, Gallery, Image, SeoBlock,
    NewsPromotions, Page, PageContact, Banner, Content,
    BackgroundBanner, ContactsPageSeo, MainPage, EmailTemplate
)
from src.main.models import Timetable, Booking
import config.settings as settings
User = get_user_model()


class Command(BaseCommand):
    help = 'Initialize database with sample data for development/testing'

    def __init__(self):
        super().__init__()
        self.base_path = os.path.join(settings.BASE_DIR, 'gallery')


    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before initialization',
        )

    def get_image_file(self, image_path):
        full_path = os.path.join(self.base_path, image_path)
        self.stdout.write(self.style.WARNING(full_path))
        try:
            with open(full_path, 'rb') as f:
                return ContentFile(f.read(), name=os.path.basename(image_path))
        except FileNotFoundError:
            self.stdout.write(self.style.WARNING(f'Image not found: {full_path}'))

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write(self.style.WARNING('Clearing existing data...'))
            self.clear_data()

        self.stdout.write(self.style.SUCCESS('Starting database initialization...'))

        # Create data in order of dependencies
        self.create_superuser()
        self.create_users()
        self.create_cinemas()
        self.create_movies()
        self.create_news_and_promotions()
        self.create_pages()
        self.create_contact_page()
        self.create_main_page()
        self.create_banners()
        self.create_timetables()
        self.create_bookings()
        self.create_email_template()

        self.stdout.write(self.style.SUCCESS('Database initialization completed!'))

    def clear_data(self):
        models_to_clear = [
            Booking, Timetable, Content, Banner, BackgroundBanner,
            NewsPromotions, Page, PageContact, ContactsPageSeo, MainPage,
            Image, Gallery, Movie, Hall, Cinema, SeoBlock
        ]

        for model in models_to_clear:
            count = model.objects.count()
            model.objects.all().delete()
            self.stdout.write(f'  Deleted {count} {model.__name__} objects')

        User.objects.filter(is_staff=False, is_superuser=False).delete()

    def create_superuser(self):
        if not User.objects.filter(email='admin@gmail.com').exists():
            User.objects.create_superuser(
                email='admin@gmail.com',
                password='admin123',
                first_name='Admin',
                last_name='User',
                is_staff=True,
                is_superuser=True,
            )
            self.stdout.write(self.style.SUCCESS('  Created superuser (admin@gmail.com/admin123)'))

    def create_users(self):
        users_data = [
            {'email': 'ivan_ivanchenko@yopmail.com', 'first_name': 'Иван', 'last_name': 'Иванченко', 'sex': 'M'},
            {'email': 'maria_petrenko@yopmail.com', 'first_name': 'Мария', 'last_name': 'Петренко', 'sex': 'F'},
            {'email': 'petr_sidorov@yopmail.com', 'first_name': 'Петр', 'last_name': 'Сидоров', 'sex': 'M'},
            {'email': 'anna_kozlova@yopmail.com', 'first_name': 'Анна', 'last_name': 'Козлова', 'sex': 'F'},
        ]

        for user_data in users_data:
            if not User.objects.filter(email=user_data['email']).exists():
                User.objects.create_user(
                    email=user_data['email'],
                    password='password123',
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name'],
                    sex=user_data.get('sex', 'M'),
                    date_of_birth=date(2000, 1, 1)
                )

        self.stdout.write(self.style.SUCCESS(f'  Created {len(users_data)} users'))

    def create_cinemas(self):
        cinema_data = [
            {
                'title_ru': 'Мультиплекс',
                'title_uk': 'Мультиплекс',
                'logo': 'cinemas/logos/unnamed.png',
                'banner': 'cinemas/banners/Multiplex_Cinema.jpeg'
            },
            {
                'title_ru': 'Хелиос',
                'title_uk': 'Хеліос',
                'logo': 'cinemas/logos/Helios_Kielce_Logo.jpg',
                'banner': 'cinemas/banners/Helios_Kielce_Image.jpeg'
            },
        ]
        top_banners = [
            'halls/banners/Image_from_palazzo.jpg',
            'halls/banners/Cinema_Promotions.jpeg'
        ]
        for data in cinema_data:
            if not Cinema.objects.filter(title_ru=data['title_ru']).exists():
                cinema_gallery = Gallery.objects.create()
                cinema_seo = SeoBlock.objects.create(
                    url=f'https://kinocms.com/cinema/{data["title_ru"].lower()}',
                    title=data['title_ru'],
                    keywords='кинотеатр, залы, сеансы',
                    description=f'Кинотеатр {data["title_ru"]}'
                )

                cinema = Cinema.objects.create(
                    title_ru=data['title_ru'],
                    title_uk=data['title_uk'],
                    description_ru='Современный кинотеатр с комфортными залами',
                    description_uk='Сучасний кінотеатр з комфортними залами',
                    conditions_ru='Работаем ежедневно с 9:00 до 23:00',
                    conditions_uk='Працюємо щодня з 9:00 до 23:00',
                    logo=self.get_image_file(data['logo']),
                    top_banner=self.get_image_file(data['banner']),
                    gallery=cinema_gallery,
                    seo=cinema_seo
                )

                for hall_num in range(1, 2):
                    hall_gallery = Gallery.objects.create()
                    hall_seo = SeoBlock.objects.create(
                        url=f'https://kinocms.com/cinema/{data["title_ru"].lower()}/hall/{hall_num}',
                        title=data['title_ru'],
                        keywords='кинотеатр, залы, сеансы',
                        description=f'Кинотеатр {data["title_ru"]}'
                    )
                    Hall.objects.create(
                        cinema=cinema,
                        number=hall_num,
                        description_ru=f'Описание для зала {hall_num}',
                        description_uk=f'Описа для зала {hall_num}',
                        schema=self.get_image_file('halls/schemas/Cinema_Hall_Diagram.jpg'),
                        top_banner=self.get_image_file(top_banners[hall_num-1]),
                        gallery=hall_gallery,
                        seo=hall_seo
                    )

        self.stdout.write(self.style.SUCCESS(f'  Created cinemas with halls'))

    def create_movies(self):
        movies_data = [
            {
                'title_ru': 'Интерстеллар', 'title_uk': 'Інтерстеллар',
                'description_ru': 'огда в будущем Земля станет непригодной для жизни, фермеру и бывшему пилоту НАСА Джозефу Куперу поручают вместе с командой исследователей управлять космическим кораблем, чтобы найти новую планету для человечества.',
                'description_uk': 'Коли в майбутньому Земля стає непридатною для життя, фермер і колишній пілот NASA Джозеф Купер отримує завдання пілотувати космічний корабель разом з командою дослідників, щоб знайти нову планету для людей.',
                'main_picture': 'movies/Interstellar.jpg',
                'url_trailer': 'https://www.youtube.com/watch?v=zSWdZVtXT7E',
                'is_2d': True, 'is_3d': True, 'is_imax': True,
                'release_date': date.today()
            },
            {
                'title_ru': 'Человек-паук: Нет пути домой', 'title_uk': 'Людина-павук: Нема шляху додому',
                'description_ru': 'Человек-паук обращается за помощью к Доктору Стрэнджу, чтобы забыть о своей раскрытой тайне — личности Питера Паркера. Однако заклинание Стрэнджа идёт ужасно не так, как планировалось, и в их вселенную проникают незваные гости.',
                'description_uk': 'Людина-павук звертається за допомогою до Доктора Стренджа, щоб забути свою розкриту таємну особистість як Пітера Паркера. Однак чари Стренджа жахливо спрацьовують, що призводить до проникнення небажаних гостей у їхній всесвіт.',
                'main_picture': 'movies/chelovek-pauk-2021-5.jpg',
                'url_trailer': 'https://www.youtube.com/watch?v=V0hagz_8L3M',
                'is_2d': True, 'is_3d': True, 'is_imax': False,
                'release_date': date.today() - timedelta(days=5)
            },
        ]

        for movie_data in movies_data:
            if not Movie.objects.filter(title_ru=movie_data['title_ru']).exists():
                gallery = Gallery.objects.create()
                seo = SeoBlock.objects.create(
                    url=movie_data['title_ru'].lower().replace(' ', '-'),
                    title=movie_data['title_ru'],
                    keywords='фильм, кино',
                    description=movie_data['description_ru']
                )

                Movie.objects.get_or_create(
                    title_ru=movie_data['title_ru'],
                    title_uk=movie_data['title_uk'],
                    description_ru=movie_data['description_ru'],
                    description_uk=movie_data['description_uk'],
                    main_picture=self.get_image_file(movie_data['main_picture']),
                    url_trailer=movie_data['url_trailer'],
                    is_2d=movie_data['is_2d'],
                    is_3d=movie_data['is_3d'],
                    is_imax=movie_data['is_imax'],
                    release_date=movie_data['release_date'],
                    gallery=gallery,
                    seo=seo,
                )

        self.stdout.write(self.style.SUCCESS(f'  Created {len(movies_data)} movies'))

    def create_news_and_promotions(self):
        items_data = [
            {
                'title_ru': 'Открытие нового кинотеатра',
                'title_uk': 'Відкриття нового кінотеатру',
                'news_or_promotion': 'news'
            },
            {
                'title_ru': 'Скидка 50% по средам',
                'title_uk': 'Знижка 50% по середах',
                'news_or_promotion': 'promotions'
            },
            {
                'title_ru': 'Премьера фильма недели',
                'title_uk': 'Прем\'єра фільму тижня',
                'news_or_promotion': 'news'
            },
        ]

        for item in items_data:
            if not NewsPromotions.objects.filter(title_ru=item['title_ru']).exists():
                gallery = Gallery.objects.create()
                seo = SeoBlock.objects.create(
                    url=item['title_ru'].lower().replace(' ', '-'),
                    title=item['title_ru'],
                    keywords='новости, акции',
                    description=item['title_ru']
                )

                NewsPromotions.objects.get_or_create(
                    title_ru=item['title_ru'],
                    title_uk=item['title_uk'],
                    description_ru=f"Описание: {item['title_ru']}",
                    description_uk=f"Опис: {item['title_uk']}",
                    main_picture=self.get_image_file('gallery/Cinema_Promotions.jpeg',),
                    url=f"https://kinocms.com/{item['title_ru'].lower().replace(' ', '-')}",
                    status=True,
                    news_or_promotion=item['news_or_promotion'],
                    release_date=date.today(),
                    gallery=gallery,
                    seo=seo,
                )

        self.stdout.write(self.style.SUCCESS(f'  Created {len(items_data)} news/promotions'))

    def create_pages(self):
        pages_data = [
            {'title_ru': 'О кинотеатре', 'title_uk': 'Про кінотеатр',
             'main_picture': 'pages/GL(188851).jpg'},
            {'title_ru': 'Кафе-бар', 'title_uk': 'Кафе-бар',
             'main_picture': 'pages/images-1.jpeg'},
            {'title_ru': 'VIP зал', 'title_uk': 'VIP зал',
             'main_picture': 'pages/1beec92cef254c44b851dc5bbdd8.jpg'},
            {'title_ru': 'Реклама', 'title_uk': 'Реклама',
             'main_picture': 'pages/images.jpeg'},
            {'title_ru': 'Детская комната', 'title_uk': 'Дитяча кімната',
             'main_picture': 'pages/ud7gr3v0v15sweltyoomedjj3lf3s9xn.jpg'},
        ]

        for page_data in pages_data:
            if not Page.objects.filter(title_ru=page_data['title_ru']).exists():
                seo = SeoBlock.objects.create(
                    url=page_data['title_ru'].lower().replace(' ', '-'),
                    title=page_data['title_ru'],
                    keywords='страница',
                    description=page_data['title_ru']
                )
                gallery = Gallery.objects.create()
                Page.objects.get_or_create(
                    title_ru=page_data['title_ru'],
                    title_uk=page_data['title_uk'],
                    description_ru=f"Содержание страницы {page_data['title_ru']}",
                    description_uk=f"Зміст сторінки {page_data['title_uk']}",
                    main_picture=self.get_image_file(page_data['main_picture']),
                    creation_date=date.today(),
                    status=True,
                    gallery=gallery,
                    seo=seo,
                )

        self.stdout.write(self.style.SUCCESS(f'  Created {len(pages_data)} pages'))

    def create_contact_page(self):
        if not ContactsPageSeo.objects.exists():
            seo = SeoBlock.objects.create(
                url='f"https://kinocms.com/contact_page',
                title='Контакты',
                keywords='контакты, адрес',
                description='Контактная информация'
            )
            ContactsPageSeo.objects.create(seo=seo)

        for cinema in Cinema.objects.all():
            num = random.randint(1, 100)
            PageContact.objects.get_or_create(
                cinema_title_ru=cinema.title_ru,
                cinema_title_uk=cinema.title_uk,
                logo=cinema.logo,
                address_ru=f'ул. Центральная, {num}',
                address_uk=f'вул. Центральна, {num}',
                latitude=num,
                longitude=num,
                status=True,
            )

        self.stdout.write(self.style.SUCCESS('  Created contact page'))

    def create_main_page(self):
        if not MainPage.objects.exists():
            seo = SeoBlock.objects.create(
                url='https://kinocms.com/main_page',
                title='Main Page',
                keywords='страница',
                description='description'
            )
            MainPage.objects.create(
                phone_number1='+380501234567',
                phone_number2='+380671234567',
                seo_text_ru='Добро пожаловать в KinoCMS',
                seo_text_uk='Ласкаво просимо до KinoCMS',
                creation_date=date.today(),
                status=True,
                seo=seo,
            )
            self.stdout.write(self.style.SUCCESS('  Created main page'))

    def create_banners(self):
        banner_types = ['top', 'background', 'news_promotions']

        for banner_type in banner_types:
            banner, created = Banner.objects.get_or_create(
                banner_type=banner_type,
                speed=5,
                is_active=True,
            )

            if created:
                if banner_type == 'top':
                    for i in range(1, 4):
                        Content.objects.create(
                            banner=banner,
                            url=f'https://kinocms.com/promo{i}',
                            text_ru=f'Акция {i}',
                            text_uk=f'Акція {i}',
                            image=self.get_image_file(f'content/{i}.jpg')
                        )
                elif banner_type == 'news_promotions':
                    for i in range(1, 4):
                        Content.objects.create(
                            banner=banner,
                            url=f'https://kinocms.com/promo{i}',
                            image=self.get_image_file(f'content/{i}.jpg')
                        )
                elif banner_type == 'background':
                    BackgroundBanner.objects.create(
                        banner=banner,
                        image=self.get_image_file(f'banners/backgrounds/images.jpg'),
                        display_type='image'
                    )

        self.stdout.write(self.style.SUCCESS('  Created banners'))

    def create_timetables(self):
        movies = list(Movie.objects.filter(release_date__lte=date.today()))
        cinemas = list(Cinema.objects.all())

        if not movies or not cinemas:
            self.stdout.write(self.style.WARNING('  Skipping timetables - no movies or cinemas'))
            return

        sessions_created = 0
        today = date.today()

        for day_offset in range(7):
            session_date = today + timedelta(days=day_offset)

            for cinema in cinemas:
                halls = Hall.objects.filter(cinema=cinema)

                for hall in halls:
                    num_sessions = 3

                    for _ in range(num_sessions):
                        movie = random.choice(movies)
                        session_time = time(
                            hour=random.randint(10, 22),
                            minute=random.choice([0, 30])
                        )

                        Timetable.objects.get_or_create(
                            cinema=cinema,
                            hall=hall,
                            movie=movie,
                            date=session_date,
                            time=session_time,
                            ticket_price=random.choice([150, 180, 200, 250])
                        )
                        sessions_created += 1

        self.stdout.write(self.style.SUCCESS(f'  Created {sessions_created} timetable sessions'))

    def create_bookings(self):
        timetables = list(Timetable.objects.all())
        users = list(User.objects.filter(is_staff=False))

        if not timetables or not users:
            self.stdout.write(self.style.WARNING('  Skipping bookings - no timetables or users'))
            return

        bookings_created = 0

        for timetable in random.sample(timetables, min(20, len(timetables))):
            num_bookings = random.randint(5, 15)

            for _ in range(num_bookings):
                user = random.choice(users)
                row = random.randint(1, 10)
                column = random.randint(1, 10)

                if not Booking.objects.filter(
                        timetable=timetable,
                        row=row,
                        column=column,
                        is_free=False
                ).exists():
                    Booking.objects.create(
                        timetable=timetable,
                        user=user,
                        row=row,
                        column=column,
                        booking_price=3,
                        is_free=False,
                        book_or_buy=random.choice(['book', 'buy'])
                    )
                    bookings_created += 1

        self.stdout.write(self.style.SUCCESS(f'  Created {bookings_created} bookings'))

    def create_email_template(self):
        if not EmailTemplate.objects.exists():
            EmailTemplate.objects.create(
                name_ru='Рассылка',
                name_uk='Розсилка',
                subject_ru='Про рассылку',
                subject_uk='Про розсилку',
                html_file_ru=self.get_image_file('email_templates/example.html'),
                html_file_uk=self.get_image_file('email_templates/example.html'),
                uploaded_at=datetime.now(),
            )
        self.stdout.write(self.style.SUCCESS(f'  Created email template'))
