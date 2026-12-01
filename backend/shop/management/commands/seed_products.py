from django.core.management.base import BaseCommand
from shop.models import Product


SAMPLE_PRODUCTS = [
    {
        "title": "ست تیشرت و شلوارک پسرانه نخی",
        "price": 480000,
        "description": "ست راحت و خنک صددرصد نخ پنبه مناسب استفاده روزمره کودکان.",
        "category": "boy",
        "image": "products/boy.jpg",
    },
    {
        "title": "هودی کلاه‌دار پسرانه",
        "price": 690000,
        "description": "هودی نرم و گرم با چاپ فانتزی و دوخت باکیفیت مناسب پاییز و زمستان.",
        "category": "boy",
        "image": "products/boy.jpg",
    },
    {
        "title": "شلوار جین کمرکش پسرانه",
        "price": 550000,
        "description": "شلوار جین سبک با کمر کشی راحت برای بازی و مهمانی.",
        "category": "boy",
        "image": "products/boy.jpg",
    },
    {
        "title": "پیراهن گلدار دخترانه بهاره",
        "price": 620000,
        "description": "پیراهن نخی لطیف با طرح گلدار و دامن چین‌دار مناسب مهمانی.",
        "category": "girl",
        "image": "products/girl.jpg",
    },
    {
        "title": "ست بلوز و دامن دخترانه",
        "price": 590000,
        "description": "ست دو تکه خوش‌دوخت از پارچه نخی ضدحساسیت برای کودکان.",
        "category": "girl",
        "image": "products/girl.jpg",
    },
    {
        "title": "سویشرت فانتزی دخترانه",
        "price": 640000,
        "description": "سویشرت سبک و گرم با رنگ شاد و طراحی کودکانه.",
        "category": "girl",
        "image": "products/girl.jpg",
    },
]


class Command(BaseCommand):
    help = "اضافه کردن محصولات نمونه به دیتابیس"

    def handle(self, *args, **options):
        created_count = 0
        for item in SAMPLE_PRODUCTS:
            _, created = Product.objects.get_or_create(
                title=item["title"],
                defaults=item,
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f"{created_count} محصول نمونه اضافه شد (مجموع: {Product.objects.count()}).")
        )
