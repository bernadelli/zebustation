# hello/views.py
from django.shortcuts import render, redirect
from cadastro.models import Usuario

def hello_view(request):
    mensagem = ''

    if request.method == 'POST':
        usuario = request.POST.get('usuario')
        senha = request.POST.get('senha')

        try:
            user = Usuario.objects.get(usuario=usuario, senha=senha)

            # login bem-sucedido: gravar na sessão
            request.session['usuario_id'] = user.id
            request.session['usuario_nome'] = user.usuario
            request.session['is_logged'] = True

            # 🔥 CORREÇÃO AQUI
            return redirect('dashboard:home')

        except Usuario.DoesNotExist:
            mensagem = 'Usuário ou senha incorretos.'

    return render(request, 'hello/index.html', {'mensagem': mensagem})


def logout_view(request):
    # remove toda a sessão do usuário
    request.session.flush()
    return redirect('hello:login')  # ou para onde você quiser
