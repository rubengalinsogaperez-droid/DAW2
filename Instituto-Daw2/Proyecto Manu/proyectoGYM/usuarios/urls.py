from django.contrib.auth import views as auth_views
from django.urls import path
from django.urls import reverse_lazy

app_name = "usuarios"
#si estas autenticado django te devuelve a la vista en la que estabas redirect_authenticated_user=True,
urlpatterns = [
    path("login/",auth_views.LoginView.as_view(template_name="login.html",redirect_authenticated_user=True,),name="login",),
    # UD5.2.c
    path("logout/",auth_views.LogoutView.as_view(), name="logout"),
    # UD5.5
    path("password-reset/",auth_views.PasswordResetView.as_view(template_name="password_reset.html",
        success_url=reverse_lazy("usuarios:password_reset_done"),),name="password_reset",),
    path("password-reset/done/",auth_views.PasswordResetDoneView.as_view(template_name="password_reset_done.html",),name="password_reset_done",),
]
