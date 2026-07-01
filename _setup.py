# 최초 1회 셋업 스크립트: 관리자 계정 + 샘플 제품 생성 + 동작 점검
# 실행: python _setup.py  (migrate 를 먼저 끝낸 뒤)
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "keypuda.settings")
django.setup()

from django.contrib.auth import get_user_model
from django.test import Client
from store.models import Product

User = get_user_model()

# 1) 관리자 계정 (비밀번호는 환경변수로 받는다. 코드에 비밀번호를 남기지 않음)
_pw = os.environ.get("ADMIN_PASSWORD")
if User.objects.filter(username="admin").exists():
    print("관리자 이미 있음")
elif _pw:
    User.objects.create_superuser("admin", "", _pw)
    print("관리자 생성 완료 (username: admin)")
else:
    print("관리자 미생성. ADMIN_PASSWORD 환경변수를 설정하거나 'python manage.py createsuperuser' 로 만드세요.")

# 2) 샘플 제품
if not Product.objects.filter(slug="keypuda-one").exists():
    Product.objects.create(
        name="KeyPuda One",
        slug="keypuda-one",
        tagline="처음 자석축을 만나는 분께. 조절은 쉽게, 키감은 제대로.",
        price=169000,
        image_path="assets/product.jpg",
        description="처음 자석축을 만나는 분을 위한 입문 모델.",
        is_featured=True,
    )
    print("샘플 제품 생성: KeyPuda One")
else:
    print("샘플 제품 이미 있음")

# 3) 동작 점검 (테스트 클라이언트로 주요 페이지 응답 확인)
c = Client()
for url in ["/", "/product/keypuda-one/", "/admin/login/"]:
    print("GET", url, "->", c.get(url).status_code)

print("SETUP DONE")
