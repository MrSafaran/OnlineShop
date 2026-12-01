from django.conf import settings
from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ("boy", "پسرونه"),
        ("girl", "دخترونه"),
    ]

    title = models.CharField(max_length=200, verbose_name="عنوان محصول")
    price = models.PositiveIntegerField(verbose_name="قیمت (تومان)")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        verbose_name="دسته‌بندی",
    )
    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True,
        verbose_name="تصویر محصول",
    )
    image_url = models.URLField(
        blank=True,
        default="",
        verbose_name="لینک تصویر (اختیاری)",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        ordering = ["id"]
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"

    def __str__(self):
        return self.title


class Order(models.Model):
    STATUS_CHOICES = [
        ("paid", "پرداخت‌شده"),
        ("pending", "در انتظار"),
        ("shipped", "ارسال‌شده"),
        ("cancelled", "لغوشده"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="orders",
        verbose_name="کاربر",
    )
    total_items = models.PositiveIntegerField(default=0, verbose_name="تعداد کل کالاها")
    total_price = models.PositiveIntegerField(default=0, verbose_name="مبلغ کل (تومان)")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="paid",
        verbose_name="وضعیت",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"

    def __str__(self):
        owner = self.user.username if self.user else "مهمان"
        return f"سفارش #{self.id} ({owner})"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="سفارش",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="order_items",
        verbose_name="محصول",
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name="تعداد")
    unit_price = models.PositiveIntegerField(verbose_name="قیمت واحد (تومان)")

    class Meta:
        verbose_name = "آیتم سفارش"
        verbose_name_plural = "آیتم‌های سفارش"

    def __str__(self):
        return f"{self.product.title} × {self.quantity}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    message = models.TextField(verbose_name="پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"

    def __str__(self):
        return f"{self.name} ({self.email})"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="ایمیل")
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ عضویت")

    class Meta:
        ordering = ["-subscribed_at"]
        verbose_name = "عضو خبرنامه"
        verbose_name_plural = "اعضای خبرنامه"

    def __str__(self):
        return self.email
