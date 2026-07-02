from django.contrib import admin
from .models import Product, Inquiry

# 관리자 상단 제목을 브랜드로 바꾼다.
admin.site.site_header = "KeyPuda 관리자"
admin.site.site_title = "KeyPuda Admin"
admin.site.index_title = "스토어 관리"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """관리자에서 제품을 추가/수정. 여기서 추가하면 사이트에 바로 반영된다."""
    list_display = ("name", "price", "is_featured", "created_at")
    list_editable = ("is_featured",)            # 목록에서 바로 메인 노출 토글
    prepopulated_fields = {"slug": ("name",)}   # 제품명 입력하면 slug 자동 생성
    search_fields = ("name",)


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    """들어온 문의를 확인하는 화면. 읽기 전용으로 둔다."""
    list_display = ("name", "phone", "created_at")
    readonly_fields = ("name", "phone", "message", "created_at")
    search_fields = ("name", "phone")
