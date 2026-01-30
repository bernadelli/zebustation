from dashboard.decorators import login_required, admin_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario
from .forms import UsuarioForm


@login_required
@admin_required
def criar_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cadastro:listar_usuario')
    else:
        form = UsuarioForm()
    return render(request, 'cadastro/criar_usuario.html', {'form': form})

@login_required
@admin_required
def listar_usuario(request):
    usuarios = Usuario.objects.all()
    return render(request, 'cadastro/listar_usuario.html', {'usuarios': usuarios})

@login_required
@admin_required
def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect('cadastro:listar_usuario')
    else:
        form = UsuarioForm(instance=usuario)
    return render(request, 'cadastro/editar_usuario.html', {'form': form})


@login_required
@admin_required
def excluir_usuario(request, id):
    try:
        usuario = Usuario.objects.get(id=id)
    except Usuario.DoesNotExist:
        return redirect('cadastro:listar_usuario')

    if request.method == 'POST':
        usuario.delete()

        # 🔔 MENSAGEM DE SUCESSO
        messages.success(request, f'Usuário "{usuario.usuario}" excluído com sucesso.')

        return redirect('cadastro:listar_usuario')

    return render(request, 'cadastro/excluir_usuario.html', {'usuario': usuario})