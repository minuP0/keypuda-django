from django.contrib import admin
from django.urls import path, include

# 프로젝트 전체 주소. /admin 은 관리자, 나머지는 store 앱이 처리한다.
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("store.urls")),
]
