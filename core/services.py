from django.core.exceptions import ValidationError
import uuid
from .repositories import (
    LoteRepository,
    ProcesoRepository,
    LogisticaRepository
)

class TrazabilidadService:
    """
    Capa de Lógica de Negocio PURA
    ❌ No usa ORM
    ✅ Usa solo repositories
    """

    @staticmethod
    def crear_lote_origen(data):
        codigo = f"MNG-{str(uuid.uuid4())[:8].upper()}"

        return LoteRepository.crear(
            variedad=data['variedad'],
            finca_origen=data['finca_origen'],
            fecha_cosecha=data['fecha_cosecha'],
            cantidad_kg=data['cantidad_kg'],
            codigo_trazabilidad=codigo
        )

    @staticmethod
    def registrar_proceso(lote_id, data):
        lote = LoteRepository.obtener_por_id(lote_id)

        # Regla: no permitir procesos si fue rechazado en calidad
        if ProcesoRepository.existe_rechazo_calidad(lote):
            raise ValidationError(
                "No se pueden agregar procesos a un lote rechazado por calidad."
            )

        return ProcesoRepository.crear(
            lote=lote,
            tipo_proceso=data['tipo_proceso'],
            responsable=data['responsable'],
            resultado_aprobado=data.get('resultado_aprobado', True),
            observaciones=data.get('observaciones', '')
        )

    @staticmethod
    def registrar_envio(lote_id, data):
        lote = LoteRepository.obtener_por_id(lote_id)

        temp = float(data['temperatura_transporte'])
        if temp > 12.0:
            raise ValidationError(
                "Alerta: La temperatura excede el límite permitido (12°C)."
            )

        if not ProcesoRepository.calidad_aprobada(lote):
            raise ValidationError(
                "El lote no ha pasado el Control de Calidad."
            )

        return LogisticaRepository.crear(
            lote=lote,
            fecha_salida=data['fecha_salida'],
            temperatura_transporte=temp,
            destino_supermercado=data['destino_supermercado'],
            placa_camion=data['placa_camion']
        )

    @staticmethod
    def obtener_historia_completa(lote_id):
        lote = LoteRepository.obtener_por_id(lote_id)

        return {
            'lote': lote,
            'procesos': ProcesoRepository.listar_por_lote(lote),
            'envio': LogisticaRepository.obtener_por_lote(lote)
        }

    @staticmethod
    def listar_lotes():
        return LoteRepository.listar()
