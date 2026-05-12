
from django.contrib import admin
from django.urls import path,include
from App import views
from rest_framework.routers import DefaultRouter
from App.views import student_api


# for modelviewsets
route=DefaultRouter() #avoid manually write url
route.register("student",student_api)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.product_api.as_view(),name="product-api"),
    # 👇 this is required
    path('', include(route.urls)),
]
