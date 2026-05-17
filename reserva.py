"""
Clase Reserva: integra cliente, servicio, duración y estado con manejo de excepciones.
"""

from __future__ import annotations

from enum import Enum

from cliente import Cliente
from excepciones import (
    CalculoInconsistenteError,
    OperacionNoPermitidaError,
    ParametrosFaltantesError,
    ReservaInvalidaError,
)
from servicios import Servicio


class EstadoReserva(Enum):
    PENDIENTE = "pendiente"
    CONFIRMADA = "confirmada"
    CANCELADA = "cancelada"
    PROCESADA = "procesada"


class Reserva:
    """Vincula un cliente con un servicio, duración y ciclo de vida de la reserva."""

    def __init__(self, codigo: str, cliente: Cliente, servicio: Servicio, duracion: float) -> None:
        if not codigo or not str(codigo).strip():
            raise ParametrosFaltantesError("La reserva requiere un código único.")
        if cliente is None:
            raise ParametrosFaltantesError("La reserva requiere un cliente válido.")
        if servicio is None:
            raise ParametrosFaltantesError("La reserva requiere un servicio válido.")
        if duracion is None:
            raise ParametrosFaltantesError("La reserva requiere una duración.")

        self._codigo = str(codigo).strip()
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = float(duracion)
        self._estado = EstadoReserva.PENDIENTE
        self._costo_estimado = 0.0
        self._parametros_extra: dict = {}

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def estado(self) -> EstadoReserva:
        return self._estado

    @property
    def costo_estimado(self) -> float:
        return self._costo_estimado

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def servicio(self) -> Servicio:
        return self._servicio

    def asignar_parametros_extra(self, **kwargs) -> None:
        self._parametros_extra = dict(kwargs)

    def confirmar(
        self,
        impuesto_pct: float | None = None,
        descuento_pct: float | None = None,
    ) -> float:
        """Confirma la reserva y calcula el costo final."""
        if self._estado == EstadoReserva.CANCELADA:
            raise OperacionNoPermitidaError("No se puede confirmar una reserva cancelada.")
        if self._estado == EstadoReserva.PROCESADA:
            raise OperacionNoPermitidaError("La reserva ya fue procesada.")

        try:
            from servicios import AlquilerEquipo

            if isinstance(self._servicio, AlquilerEquipo):
                cantidad = int(self._parametros_extra.get("cantidad", 1))
                self._costo_estimado = self._servicio.calcular_costo(
                    self._duracion,
                    impuesto_pct,
                    descuento_pct,
                    cantidad=cantidad,
                )
            else:
                self._servicio.validar_parametros(self._duracion, **self._parametros_extra)
                self._costo_estimado = self._servicio.calcular_costo(
                    self._duracion, impuesto_pct, descuento_pct
                )
        except Exception as error:
            raise ReservaInvalidaError(
                f"No fue posible confirmar la reserva {self._codigo}."
            ) from error
        else:
            self._estado = EstadoReserva.CONFIRMADA
            return self._costo_estimado

    def cancelar(self, motivo: str = "") -> None:
        if self._estado == EstadoReserva.PROCESADA:
            raise OperacionNoPermitidaError("No se puede cancelar una reserva ya procesada.")
        self._estado = EstadoReserva.CANCELADA
        self._motivo_cancelacion = motivo or "Sin motivo registrado"

    def procesar(self) -> str:
        """Marca la reserva como procesada tras estar confirmada."""
        if self._estado != EstadoReserva.CONFIRMADA:
            raise OperacionNoPermitidaError(
                "Solo se pueden procesar reservas en estado confirmado."
            )
        if self._costo_estimado <= 0:
            raise CalculoInconsistenteError(
                "No se puede procesar: el costo estimado es inválido."
            )
        self._estado = EstadoReserva.PROCESADA
        return (
            f"Reserva {self._codigo} procesada | Cliente: {self._cliente.nombre} | "
            f"Servicio: {self._servicio.nombre} | Total: ${self._costo_estimado:.2f}"
        )

    def obtener_resumen(self) -> str:
        return (
            f"Reserva[{self._codigo}] {self._cliente.nombre} -> {self._servicio.nombre} | "
            f"Duración: {self._duracion} | Estado: {self._estado.value} | "
            f"Costo: ${self._costo_estimado:.2f}"
        )
