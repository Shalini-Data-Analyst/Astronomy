from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("catalog/", views.catalog, name="catalog"),
    path("objects/<int:pk>/", views.object_detail, name="object_detail"),
    path("objects/add/", views.object_create, name="object_create"),
    path("objects/<int:pk>/edit/", views.object_edit, name="object_edit"),
    path("objects/<int:pk>/delete/", views.object_delete, name="object_delete"),
    path("accounts/signup/", views.signup, name="signup"),
    path("accounts/login/", auth_views.LoginView.as_view(template_name="core/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
    path("inquiry/", views.inquiry, name="inquiry"),
]
