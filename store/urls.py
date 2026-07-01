from django.urls import path
from . import views

# store 앱의 주소들. 메인 keypuda/urls.py 에서 include 된다.
urlpatterns = [
    path("", views.home, name="home"),
    path("product/<slug:slug>/", views.product_detail, name="product_detail"),
    path("contact/", views.contact, name="contact"),
]
