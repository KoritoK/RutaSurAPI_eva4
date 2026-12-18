"""
URL configuration for rutaSurAPI project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from taller.views import (
    ClienteList, ClienteDetail,
    CategoriaList, CategoriaDetail,
    VehiculoList, VehiculoDetail,
    OrdenList, OrdenDetail,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/clientes/', ClienteList.as_view()),
    path('api/clientes/<int:pk>/', ClienteDetail.as_view()),

    path('api/categorias/', CategoriaList.as_view()),
    path('api/categorias/<int:pk>/', CategoriaDetail.as_view()),

    path('api/vehiculos/', VehiculoList.as_view()),
    path('api/vehiculos/<int:pk>/', VehiculoDetail.as_view()),

    path('api/ordenes/', OrdenList.as_view()),
    path('api/ordenes/<int:pk>/', OrdenDetail.as_view()),
]
