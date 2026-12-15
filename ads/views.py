from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpRequest, HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from .forms import AdForm
from .models import Ad, Category

def ad_list(request: HttpRequest) -> HttpResponse:
    ads = Ad.objects.all().order_by("-created_at")
    categories = Category.objects.all()

    search = request.GET.get("search", "").strip()
    if search:
        ads = ads.filter(Q(title__icontains=search) | Q(description__icontains=search))

    category_id = request.GET.get("category", "").strip()
    if category_id:
        ads = ads.filter(category_id=category_id)

    paginator = Paginator(ads, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "ads/list.html",
        {
            "page_obj": page_obj,
            "categories": categories,
            "search": search,
            "selected_category": category_id,
        },
    )

def ad_detail(request: HttpRequest, id: int) -> HttpResponse:
    ad = get_object_or_404(Ad, id=id)
    return render(request, "ads/detail.html", {"ad": ad})

@login_required
def my_ads(request: HttpRequest) -> HttpResponse:
    ads = Ad.objects.filter(author=request.user).order_by("-created_at")
    return render(request, "ads/my_ads.html", {"ads": ads})

@login_required
def ad_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = AdForm(request.POST)
        if form.is_valid():
            ad = form.save(commit=False)
            ad.author = request.user
            ad.save()
            return redirect("ad_detail", id=ad.id)
    else:
        form = AdForm()

    return render(request, "ads/form.html", {"form": form, "title": "Создать объявление"})

@login_required
def ad_edit(request: HttpRequest, id: int) -> HttpResponse:
    ad = get_object_or_404(Ad, id=id)
    if ad.author != request.user:
        return HttpResponseForbidden("Вы не можете редактировать чужое объявление.")

    if request.method == "POST":
        form = AdForm(request.POST, instance=ad)
        if form.is_valid():
            form.save()
            return redirect("ad_detail", id=ad.id)
    else:
        form = AdForm(instance=ad)

    return render(request, "ads/form.html", {"form": form, "title": "Редактировать объявление"})

@login_required
def ad_delete(request: HttpRequest, id: int) -> HttpResponse:
    ad = get_object_or_404(Ad, id=id)
    if ad.author != request.user:
        return HttpResponseForbidden("Вы не можете удалить чужое объявление.")

    if request.method == "POST":
        ad.delete()
        return redirect("ad_list")

    return render(request, "ads/delete.html", {"ad": ad})

def register(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("ad_list")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})
