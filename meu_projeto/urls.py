from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views 
from blog import views as blog_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', blog_views.home, name='home'),
    
    
    # Login original (exercício 1)
    #path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    #login do exércicio 2
    path('login-exercicio2/', blog_views.login_exercicio2, name='login'),

    # Logout 
    path('logout/', auth_views.LogoutView.as_view(template_name='logout.html'), name='logout'),
    
    #cadastro?
    path('signup/', blog_views.signup, name='signup'),

    #perfil
    path('profile/', blog_views.profile, name='profile'),
    
    #pessoas
    path('pessoas/', blog_views.lista_pessoas, name='lista_pessoas'),
    # Pedir o email
    path('password_reset/', 
         auth_views.PasswordResetView.as_view(template_name='recup.html'), 
         name='password_reset'),

    # email enviado
    path('password_reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='senhafeita.html'), 
         name='password_reset_done'),

    # Link que a pessoa clica no email para digitar a nova senha
    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), 
         name='password_reset_confirm'),

    # senha alterada
    path('reset/done/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='senhafeita.html'), 
         name='password_reset_complete'),
         
    # --- ALTERAR SENHA ESTANDO LOGADO ---
    path('password_change/', 
         auth_views.PasswordChangeView.as_view(template_name='passchange.html'), 
         name='password_change'),

    path('password_change/done/', 
         auth_views.PasswordChangeDoneView.as_view(template_name='passchangedone.html'), 
         name='password_change_done'),
]