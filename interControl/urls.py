# recepcion/urls.py
from django.urls import path
from .views import recepcion_list, add_list, actualizar_estado, eliminar_recepcion, index

urlpatterns = [
    path('', index, name='index'),
    path('recepciones/', recepcion_list, name='recepcion_list'),
    path('recepciones/agregar/', add_list, name='add_list'),
    path('recepciones/<int:recepcion_id>/estado/', actualizar_estado, name='actualizar_estado'),
    path('recepciones/<int:recepcion_id>/eliminar/', eliminar_recepcion, name='eliminar_recepcion'),
]
