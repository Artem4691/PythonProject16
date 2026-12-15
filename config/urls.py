"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.contrib import admin
from django.urls import include, path
from ads.views import (
    ad_create,
    ad_delete,
    ad_detail,
    ad_edit,
    ad_list,
    my_ads,
    register,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/register/", register, name="register"),
    path("", ad_list, name="ad_list"),
    path("my/", my_ads, name="my_ads"),
    path("create/", ad_create, name="ad_create"),
    path("<int:id>/", ad_detail, name="ad_detail"),
    path("<int:id>/edit/", ad_edit, name="ad_edit"),
    path("<int:id>/delete/", ad_delete, name="ad_delete"),
]
