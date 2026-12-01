import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=150, verbose_name="نام")),
                ("email", models.EmailField(max_length=254, verbose_name="ایمیل")),
                ("message", models.TextField(verbose_name="پیام")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")),
            ],
            options={
                "verbose_name": "پیام تماس",
                "verbose_name_plural": "پیام‌های تماس",
                "ordering": ["-created_at"],
            },
        ),
        migrations.CreateModel(
            name="NewsletterSubscriber",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("email", models.EmailField(max_length=254, unique=True, verbose_name="ایمیل")),
                ("subscribed_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ عضویت")),
            ],
            options={
                "verbose_name": "عضو خبرنامه",
                "verbose_name_plural": "اعضای خبرنامه",
                "ordering": ["-subscribed_at"],
            },
        ),
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200, verbose_name="عنوان محصول")),
                ("price", models.PositiveIntegerField(verbose_name="قیمت (تومان)")),
                ("description", models.TextField(blank=True, verbose_name="توضیحات")),
                ("category", models.CharField(choices=[("boy", "پسرونه"), ("girl", "دخترونه")], max_length=20, verbose_name="دسته‌بندی")),
                ("image", models.ImageField(blank=True, null=True, upload_to="products/", verbose_name="تصویر محصول")),
                ("image_url", models.URLField(blank=True, default="", verbose_name="لینک تصویر (اختیاری)")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")),
            ],
            options={
                "verbose_name": "محصول",
                "verbose_name_plural": "محصولات",
                "ordering": ["id"],
            },
        ),
        migrations.CreateModel(
            name="Order",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("total_items", models.PositiveIntegerField(default=0, verbose_name="تعداد کل کالاها")),
                ("total_price", models.PositiveIntegerField(default=0, verbose_name="مبلغ کل (تومان)")),
                ("status", models.CharField(choices=[("paid", "پرداخت‌شده"), ("pending", "در انتظار"), ("shipped", "ارسال‌شده"), ("cancelled", "لغوشده")], default="paid", max_length=20, verbose_name="وضعیت")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")),
                ("user", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="orders", to=settings.AUTH_USER_MODEL, verbose_name="کاربر")),
            ],
            options={
                "verbose_name": "سفارش",
                "verbose_name_plural": "سفارش‌ها",
                "ordering": ["-created_at"],
            },
        ),
        migrations.CreateModel(
            name="OrderItem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("quantity", models.PositiveIntegerField(default=1, verbose_name="تعداد")),
                ("unit_price", models.PositiveIntegerField(verbose_name="قیمت واحد (تومان)")),
                ("order", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="items", to="shop.order", verbose_name="سفارش")),
                ("product", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="order_items", to="shop.product", verbose_name="محصول")),
            ],
            options={
                "verbose_name": "آیتم سفارش",
                "verbose_name_plural": "آیتم‌های سفارش",
            },
        ),
    ]
