# 제품 라인업 시드: One(실사용 모델) + Pro/Silent(시제품)
# 실행: python seed_lineup.py  (migrate 이후)
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "keypuda.settings")
django.setup()

from store.models import Product

Product.objects.update_or_create(slug="keypuda-one", defaults=dict(
    name="KeyPuda One",
    tagline="제가 직접 쓰고 있는 모델입니다. 처음 자석축을 만나는 분께, 조절은 쉽게 키감은 제대로.",
    price=269700, image_path="assets/product.jpg",
    switch_type="TTC 엘프 킹 HE (자석축)", actuation="0.1 - 4.0mm", layout="텐키리스 (87키)",
    connection="유선 USB-C", polling_rate="최대 8000Hz",
    os_support="Windows, macOS", warranty="구매일로부터 1년",
    description=(
        "스위치: TTC 엘프 킹 HE — 자석축 리니어. 걸림 없이 부드러운 타건감.\n"
        "작동 압력: 32gf\n"
        "스프링: 17mm, 탄력 있고 빠른 반발력\n"
        "스템: 티파니 블루, 박스형 방진 스템\n"
        "하우징: 투명 상부로 RGB 투과율 극대화\n"
        "바닥면: 통풍과 발열 제어용 냉각 구멍 2개\n"
        "윤활: 공장 윤활로 서걱임 없이 매끄러움"
    ),
    is_featured=True, is_prototype=False,
))

Product.objects.update_or_create(slug="keypuda-pro", defaults=dict(
    name="KeyPuda Pro",
    tagline="빠른 반응에 집중한 게이밍 시제품. 가벼운 키압과 즉각적인 입력.",
    price=0, image_path="assets/product.jpg",
    switch_type="자석축(홀이펙트)", actuation="0.1 - 3.5mm", layout="텐키리스 (87키)",
    connection="유선 USB-C", polling_rate="최대 8000Hz",
    os_support="Windows, macOS", warranty="-",
    description="게이밍에 초점을 맞춰 개발 중인 시제품입니다.",
    is_featured=False, is_prototype=True,
))

Product.objects.update_or_create(slug="keypuda-silent", defaults=dict(
    name="KeyPuda Silent",
    tagline="조용한 환경을 위한 업무용 시제품. 묵직하고 안정적인 키감, 소음 최소화.",
    price=0, image_path="assets/product.jpg",
    switch_type="자석축(홀이펙트)", actuation="0.2 - 4.0mm", layout="텐키리스 (87키)",
    connection="유선 USB-C / 2.4GHz 무선", polling_rate="최대 1000Hz",
    os_support="Windows, macOS", warranty="-",
    description="조용한 사용 환경에 맞춰 개발 중인 시제품입니다.",
    is_featured=False, is_prototype=True,
))

print("라인업 시드 완료. 총 제품:", Product.objects.count())
