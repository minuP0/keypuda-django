from django.db import models


class Product(models.Model):
    """제품(키보드) 모델. 관리자 페이지에서 추가하면 사이트에 자동으로 노출된다."""
    name = models.CharField("제품명", max_length=100)
    slug = models.SlugField("URL 주소", unique=True, help_text="상세 페이지 주소에 쓰입니다 (예: keypuda-one)")
    tagline = models.CharField("한 줄 소개", max_length=200, blank=True)
    price = models.PositiveIntegerField("가격(원)", default=0)

    # 스펙
    switch_type = models.CharField("스위치", max_length=100, default="자석축(홀이펙트)")
    actuation = models.CharField("키압 조절 범위", max_length=100, default="0.1 - 4.0mm")
    layout = models.CharField("배열", max_length=100, default="텐키리스 (87키)")
    connection = models.CharField("연결", max_length=100, default="유선 USB-C / 2.4GHz 무선")
    polling_rate = models.CharField("폴링레이트", max_length=50, default="최대 1000Hz")
    os_support = models.CharField("호환 OS", max_length=100, default="Windows, macOS")
    warranty = models.CharField("보증", max_length=100, default="구매일로부터 1년")

    description = models.TextField("설명", blank=True)
    image_path = models.CharField(
        "대표 이미지 경로", max_length=200, default="assets/product.jpg",
        help_text="static 폴더 기준 경로 (예: assets/product.jpg)",
    )
    is_featured = models.BooleanField("메인 노출", default=True)
    is_prototype = models.BooleanField("시제품 여부", default=False)
    created_at = models.DateTimeField("등록일", auto_now_add=True)

    class Meta:
        verbose_name = "제품"
        verbose_name_plural = "제품"
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return self.name


class Inquiry(models.Model):
    """문의. 사이트 하단 문의 폼으로 들어온 내용이 여기에 저장된다."""
    name = models.CharField("이름", max_length=50)
    phone = models.CharField("연락처", max_length=50)
    message = models.TextField("문의 내용")
    created_at = models.DateTimeField("접수 시각", auto_now_add=True)

    class Meta:
        verbose_name = "문의"
        verbose_name_plural = "문의"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.created_at:%Y-%m-%d %H:%M})"
