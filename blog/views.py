from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Pessoa
# Home (exercicio 1)
def home(request):
    return render(request, 'home.html')

# Cadastro (exercicio 1)
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

# Perfil
@login_required
def profile(request):
    return render(request, 'profile.html')

#Pessoa (exercicio 2)
def lista_pessoas(request):
    pessoas = Pessoa.objects.all()
    return render(request, 'lista_pessoas.html', {'pessoas': pessoas})

# exercicio 2
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def login_exercicio2(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        s = request.POST.get('password')

        print("\n" + "="*40)
        print(f" Dados do usuario:")
        print(f" Usuário digitado: {u}")
        print(f" Senha digitada:   {s}")
        print("="*40 + "\n")

        user = authenticate(request, username=u, password=s)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Usuário ou senha incorretos")
    
    return render(request, 'login_exercicio2.html')