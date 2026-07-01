# KeyPuda (Django 버전)

KeyPuda 브랜드 사이트의 **Django(파이썬 백엔드) 버전**입니다. 정적 HTML 버전과 같은 화면이지만, 제품을 데이터베이스로 관리하고 문의 폼이 실제로 저장되도록 만든 풀스택 버전입니다.

> 정적 버전: 프론트엔드/자체호스팅 증명 · Django 버전: 백엔드/풀스택 증명

## 이 버전이 보여주는 것
- 제품을 DB 모델로 관리하고, 관리자 페이지에서 추가하면 사이트에 자동 반영
- 문의 폼이 실제로 작동: 입력 내용이 DB에 저장되고 관리자에서 확인 가능
- Django 템플릿(상속, 정적 파일, URL 역참조, CSRF) 사용

## 폴더 구조 (핵심만)
```
KeyPuda-Django/
├─ manage.py              Django 명령 실행 도구
├─ keypuda/               프로젝트 설정
│  ├─ settings.py         앱 등록, 템플릿/정적파일 경로, DB 설정
│  └─ urls.py             전체 주소 (admin + store 연결)
├─ store/                 우리 앱
│  ├─ models.py           제품(Product), 문의(Inquiry) 데이터 구조
│  ├─ admin.py            관리자 페이지에 모델 등록
│  ├─ views.py            화면을 그리는 함수 (home, product_detail, contact)
│  └─ urls.py             store 앱 주소
├─ templates/store/       화면(HTML)
│  ├─ base.html           공통 뼈대 (nav, footer)
│  ├─ home.html           메인 페이지
│  └─ product.html        제품 상세
└─ static/                css, js, 이미지
```

## 실행 방법
```
# 1) 가상환경 권장 (선택)
# 2) 패키지 설치
pip install -r requirements.txt

# 3) DB 만들기 (모델 -> 실제 테이블)
python manage.py makemigrations
python manage.py migrate

# 4) 관리자 계정 만들기
python manage.py createsuperuser

# 5) 서버 실행
python manage.py runserver
```
브라우저에서 http://127.0.0.1:8000 (사이트), http://127.0.0.1:8000/admin (관리자).

## 흐름 한눈에 보기 (학습용)
1. 사용자가 주소로 접속 → `keypuda/urls.py` → `store/urls.py` 가 어떤 `views` 함수를 부를지 결정
2. `views.py` 함수가 DB(`models.py`)에서 데이터를 꺼내 `templates` 에 넘김
3. 템플릿이 그 데이터로 HTML을 완성해 사용자에게 보여줌
4. 문의 폼 제출 → `contact` 뷰 → `Inquiry` 테이블에 저장 → 관리자에서 확인

## 배포 메모
정적 호스팅(클라우드플레어 등)이 아니라 **파이썬 서버**가 필요합니다. PythonAnywhere 무료 티어, Render, Railway 등에 올리면 됩니다.
