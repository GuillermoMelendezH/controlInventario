# recepcion/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .forms import RecepcionForm
from .forms_estado import EstadoUpdateForm
from .models import Recepcion

def index(request):
    return render(request, 'index.html', {})

@login_required(login_url="/admin/login/")
@permission_required("recepcion.view_recepcion", login_url="/admin/login/")  # usa los permisos por defecto
def recepcion_list(request):
    datos = Recepcion.objects.all()

    equipo = request.GET.get("Equipo")
    estado = request.GET.get("Estado")

    if equipo:
        datos = datos.filter(Equipo__icontains=equipo)   # __icontains correcto
    if estado:
        datos = datos.filter(Estado__icontains=estado)   # filtra por Estado

    context = {'datos': datos}
    return render(request, 'recepcion_list.html', context)

@login_required(login_url="/admin/login/")
@permission_required("recepcion.add_recepcion", login_url="/admin/login/")
def add_list(request):
    if request.method == 'POST':
        form = RecepcionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('recepcion_list')
    else:
        form = RecepcionForm()

    return render(request, 'add_list.html', {'form': form})

@login_required(login_url="/admin/login/")
@permission_required("recepcion.change_recepcion", login_url="/admin/login/")
def actualizar_estado(request, recepcion_id):
    recepcion = get_object_or_404(Recepcion, id=recepcion_id)

    if request.method == 'POST':
        form = EstadoUpdateForm(request.POST, instance=recepcion)
        if form.is_valid():
            form.save()
            return redirect('recepcion_list')  # redirige solo si es válido
        # si no es válido, vuelve a mostrar el formulario con errores
    else:
        form = EstadoUpdateForm(instance=recepcion)

    return render(request, 'estadoform.html', {'form': form, 'recepcion': recepcion})

@login_required(login_url="/admin/login/")
@permission_required("recepcion.delete_recepcion", login_url="/admin/login/")
def eliminar_recepcion(request, recepcion_id):
    recepcion = get_object_or_404(Recepcion, id=recepcion_id)
    if request.method == 'POST':
        recepcion.delete()
        return redirect('recepcion_list')
    # Si alguien entra por GET, lo mandamos a la lista (o podrías mostrar confirmación)
    return redirect('recepcion_list')
