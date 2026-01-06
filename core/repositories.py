from .models import LoteCultivo, ProcesoTransformacion, LogisticaEnvio

class LoteRepository:

    @staticmethod
    def listar():
        return LoteCultivo.objects.all().order_by('-id')

    @staticmethod
    def obtener_por_id(lote_id):
        return LoteCultivo.objects.get(id=lote_id)

    @staticmethod
    def crear(**data):
        return LoteCultivo.objects.create(**data)


class ProcesoRepository:

    @staticmethod
    def crear(**data):
        return ProcesoTransformacion.objects.create(**data)

    @staticmethod
    def existe_rechazo_calidad(lote):
        return lote.procesos.filter(
            tipo_proceso='CALIDAD',
            resultado_aprobado=False
        ).exists()

    @staticmethod
    def calidad_aprobada(lote):
        return lote.procesos.filter(
            tipo_proceso='CALIDAD',
            resultado_aprobado=True
        ).exists()

    @staticmethod
    def listar_por_lote(lote):
        return lote.procesos.all().order_by('fecha_proceso')


class LogisticaRepository:

    @staticmethod
    def crear(**data):
        return LogisticaEnvio.objects.create(**data)

    @staticmethod
    def obtener_por_lote(lote):
        return getattr(lote, 'logisticaenvio', None)
