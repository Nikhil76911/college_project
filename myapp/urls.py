from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='login'),
    path('home/', views.home, name='home'),

    # ============= admin ======================================================================
    path('view-users/', views.view_users, name='view_users'),
    path('manage-traffic-sign/', views.manage_traffic_sign, name='manage_traffic_sign'),
    path('view-complaint/', views.view_complaint, name='view_complaint'),
    path('manage-authority/', views.manage_authority, name='manage_authority'),
    path('view-spot-problem/', views.view_spot_problem, name='view_spot_problem'),
    path('approve/<int:id>/', views.approve_authority, name='approve_authority'),
    path('reject/<int:id>/', views.reject_authority, name='reject_authority'),


   # ===============================Authority========================================================

    path('login_user/', views.login_user, name='login_user'),
    path('authority_register/', views.authority_register, name='authority_register'),


    # ================== user =================================================================
    path('user_register/', views.user_register, name='user_register'),
    path('user_profile/',views.user_profile,name='user_profile'),
    path("user_forgot_password/", views.user_forgot_password, name="user_forgot_password"),

]





