from django.contrib import admin
from django.urls import path
from vbuy import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Churn_Rate, name='churnrate'),
]