from django.contrib import admin
from django.urls import path
from orders.views import create_order_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', create_order_view, name='home'),
]
