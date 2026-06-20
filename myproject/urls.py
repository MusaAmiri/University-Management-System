from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views # ۱. وارد کردن سیستم احراز هویت جنگو

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # ۲. آدرس صفحه ورود با نام اختصاصی 'login'
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    
    # ۳. آدرس دکمه خروج با نام اختصاصی 'logout' (حل کننده ارور شما)
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('', include('students.urls')),
]