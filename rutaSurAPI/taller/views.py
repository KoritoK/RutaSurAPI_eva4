from django.db.models import ProtectedError
from rest_framework import generics, mixins, status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from taller.serializers import (
    ClienteSerializer,
    CategoriaServicioSerializer,
    VehiculoSerializer,
    OrdenTrabajoSerializer,
)


# El destroy() de DRF no controla el PROTECT de los modelos y terminaria en error 500.
# Este mixin hace lo mismo, pero responde 400 cuando hay ordenes asociadas.
class EliminarMixin(mixins.DestroyModelMixin):
    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {'error': 'No se puede eliminar porque tiene órdenes de trabajo asociadas.'},
                status=status.HTTP_400_BAD_REQUEST,
            )


# ---------- Clientes ----------

class ClienteList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Cliente.objects.order_by('id')
    serializer_class = ClienteSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class ClienteDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, EliminarMixin, generics.GenericAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)


# ---------- Categorias ----------

class CategoriaList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = CategoriaServicio.objects.order_by('id')
    serializer_class = CategoriaServicioSerializer

    # Filtro opcional: /api/categorias/?activa=true
    def get_queryset(self):
        categorias = super().get_queryset()
        activa = self.request.query_params.get('activa')

        if activa is None:
            return categorias
        if activa.lower() not in ('true', 'false'):
            raise ValidationError({'activa': 'El filtro activa debe ser true o false.'})
        return categorias.filter(activa=activa.lower() == 'true')

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class CategoriaDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, EliminarMixin, generics.GenericAPIView):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)


# ---------- Vehiculos ----------

class VehiculoList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Vehiculo.objects.select_related('propietario').order_by('id')
    serializer_class = VehiculoSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class VehiculoDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, EliminarMixin, generics.GenericAPIView):
    queryset = Vehiculo.objects.select_related('propietario')
    serializer_class = VehiculoSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)


# ---------- Ordenes de trabajo ----------

class OrdenList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = OrdenTrabajo.objects.select_related('vehiculo__propietario', 'categoria').order_by('id')
    serializer_class = OrdenTrabajoSerializer

    # Filtro opcional: /api/ordenes/?estado=FINALIZADA
    def get_queryset(self):
        ordenes = super().get_queryset()
        estado = self.request.query_params.get('estado')
        if estado:
            ordenes = ordenes.filter(estado=estado.upper())
        return ordenes

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class OrdenDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, EliminarMixin, generics.GenericAPIView):
    queryset = OrdenTrabajo.objects.select_related('vehiculo__propietario', 'categoria')
    serializer_class = OrdenTrabajoSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)
