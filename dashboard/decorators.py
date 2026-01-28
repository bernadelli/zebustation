from django.shortcuts import redirect
from django.contrib import messages

def login_required(view_func):
    """
    Decorator que exige que o usuário esteja logado.
    """
    def wrapper(request, *args, **kwargs):
        if 'usuario_nome' not in request.session:
            messages.warning(request, 'Sessão expirada. Faça login novamente.')
            return redirect('hello:login')
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_required(view_func):
    """
    Decorator que permite acesso apenas ao usuário 'Bernadelli'.
    Redireciona para o dashboard se o usuário não for administrador.
    """
    def wrapper(request, *args, **kwargs):
        usuario = request.session.get('usuario_nome', '').lower()
        if usuario != 'bernadelli':
            messages.error(request, 'Acesso restrito ao administrador.')
            return redirect('dashboard_home')
        return view_func(request, *args, **kwargs)
    return wrapper
