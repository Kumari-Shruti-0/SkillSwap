from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from myapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_page,name="home"),
    path('browse-skills/', views.browse_page,name="browse"),
    path('log-in-page/', views.login_page,name="login"),
    path('sign-up-page/', views.signup_page,name="signup"),
    path('post-skill/', views.post_skill,name="postskill"),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout')
]
