from django.contrib.auth.models import User
from rest_framework import generics, status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import NewsletterSubscriber, Order, Product
from .serializers import (
    ContactMessageSerializer,
    LoginSerializer,
    NewsletterSubscriberSerializer,
    OrderCreateSerializer,
    OrderReadSerializer,
    ProductSerializer,
    SignupSerializer,
)


class ProductListView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all()
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(category=category)
        return queryset


class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class SignupView(APIView):
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                "token": token.key,
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                },
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        email = serializer.validated_data["email"].lower()
        password = serializer.validated_data["password"]

        user = User.objects.filter(email__iexact=email).first()
        if not user or not user.check_password(password) or not user.is_active:
            return Response(
                {"detail": "ایمیل یا رمز عبور اشتباه است."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                "token": token.key,
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                },
            },
            status=status.HTTP_200_OK,
        )


class OrderListCreateView(APIView):
    def get(self, request):
        if not request.user.is_authenticated:
            return Response(
                {"detail": "برای مشاهده سفارش‌ها ابتدا وارد شوید."},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        orders = Order.objects.filter(user=request.user).prefetch_related("items__product")
        serializer = OrderReadSerializer(orders, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OrderCreateSerializer(data=request.data, context={"request": request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        order = serializer.save()
        return Response(OrderReadSerializer(order).data, status=status.HTTP_201_CREATED)


class ContactMessageCreateView(generics.CreateAPIView):
    serializer_class = ContactMessageSerializer


class NewsletterSubscribeView(APIView):
    def post(self, request):
        email = (request.data.get("email") or "").strip().lower()
        if not email:
            return Response(
                {"email": ["وارد کردن ایمیل الزامی است."]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        existing = NewsletterSubscriber.objects.filter(email=email).first()
        if existing:
            return Response(
                {
                    "detail": "این ایمیل قبلاً در خبرنامه ثبت شده است.",
                    "subscriber": NewsletterSubscriberSerializer(existing).data,
                },
                status=status.HTTP_200_OK,
            )

        serializer = NewsletterSubscriberSerializer(data={"email": email})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        subscriber = serializer.save()
        return Response(
            {
                "detail": "عضویت شما در خبرنامه با موفقیت ثبت شد.",
                "subscriber": NewsletterSubscriberSerializer(subscriber).data,
            },
            status=status.HTTP_201_CREATED,
        )
