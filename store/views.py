from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from .models import Product, Inquiry


def home(request):
    """메인 페이지. 메인 노출(is_featured)로 표시된 제품 하나를 화면으로 넘긴다."""
    featured = Product.objects.filter(is_featured=True).first()
    return render(request, "store/home.html", {"featured": featured})


def product_detail(request, slug):
    """제품 상세 페이지. slug로 제품을 찾고, 없으면 404를 띄운다."""
    product = get_object_or_404(Product, slug=slug)
    return render(request, "store/product.html", {"product": product})


def contact(request):
    """문의 폼 처리. POST로 들어오면 DB(Inquiry)에 저장하고 안내 메시지와 함께 메인으로 돌아간다."""
    if request.method == "POST":
        Inquiry.objects.create(
            name=request.POST.get("name", ""),
            phone=request.POST.get("phone", ""),
            message=request.POST.get("message", ""),
        )
        messages.success(request, "문의가 접수되었습니다. 곧 연락드릴게요.")
    return redirect(reverse("home") + "#contact")
