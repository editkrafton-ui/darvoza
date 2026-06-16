
from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import (
    CategoryViewSet,
    ProductViewSet,
    CartViewSet,
    OrderViewSet,
    RegisterView,
)

# ViewSet'lar uchun routerni sozlaymiz
router = SimpleRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'products', ProductViewSet, basename='product')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'orders', OrderViewSet, basename='order')

# Loyihaning barcha URL manzillari
urlpatterns = [
    # Router orqali yaratilgan barcha API manzillar (categories, products, cart, orders)
    path('', include(router.urls)),

    # Ro'yxatdan o'tish (Register) uchun alohida manzil
    path('register/', RegisterView.as_view(), name='register'),
]
































# from django.contrib import admin
# from rest_framework.routers import DefaultRouter
# from django.urls import path
# from drf_yasg.views import get_schema_view
# from drf_yasg import openapi
# from rest_framework import permissions
#
#
#
# from .views import (
#     ProductViewSet,
#     CategoryViewSet,
#     CartViewSet,
#     OrderViewSet,
#     RegisterView,
# )
#
# router = DefaultRouter()
#
# router.register('categories', CategoryViewSet)
# router.register('products', ProductViewSet)
# router.register('cart', CartViewSet)
# router.register('orders', OrderViewSet)
#
# urlpatterns = router.urls
#
# urlpatterns += [
#     path('register/', RegisterView.as_view()),
#     path('swagger/', get_schema_view().with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
#
# ]
# schema_view = get_schema_view(
#     openapi.Info(
#         title="Bahor kafe",
#         default_version='v1',
#         description="Bu API hujjatlari Swagger va Redoc orqali ko'rsatiladi",
#         terms_of_service="https://www.example.com/terms/",
#         contact=openapi.Contact(email="support@example.com"),
#         license=openapi.License(name="MIT License"),
#     ),
#     public=True,
#     permission_classes=[permissions.AllowAny],
# )
