"""
Gestor central del sistema: listas en memoria y operaciones con manejo de excepciones.
"""

from __future__ import annotations

from cliente import Cliente
from excepciones import (
    DatosInvalidosError,
    ErrorSoftwareFJ,
    ReservaInvalidaError,
    ServicioNoDisponibleError,
)
from registro_logs import RegistroEventos
from reserva import Reserva
from servicios import Servicio


class GestorSoftwareFJ:
    """Administra clientes, servicios y reservas sin base de datos."""

    def __init__(self, registro: RegistroEventos | None = None) -> None:
        self._clientes: list[Cliente] = []
        self._servicios: list[Servicio] = []
        self._reservas: list[Reserva] = []
        self._registro = registro or RegistroEventos()

    @property
    def registro(self) -> RegistroEventos:
        return self._registro

    def registrar_cliente(self, cliente: Cliente) -> str:
        try:
            cliente.validar()
        except DatosInvalidosError as error:
            self._registro.error("Cliente inválido al registrar", error)
            raise
        else:
            self._clientes.append(cliente)
            mensaje = f"Cliente registrado: {cliente.identificador}"
            self._registro.info(mensaje)
            return mensaje
        finally:
            self._registro.info(f"Intento de registro de cliente: {cliente.identificador}")

    def registrar_servicio(self, servicio: Servicio) -> str:
        try:
            servicio.validar()
        except (DatosInvalidosError, ServicioNoDisponibleError) as error:
            self._registro.error("Servicio inválido al registrar", error)
            raise
        else:
            self._servicios.append(servicio)
            mensaje = f"Servicio registrado: {servicio.identificador}"
            self._registro.info(mensaje)
            return mensaje

    def buscar_cliente(self, identificador: str) -> Cliente | None:
        for cliente in self._clientes:
            if cliente.identificador == identificador:
                return cliente
        return None

    def buscar_servicio(self, codigo: str) -> Servicio | None:
        for servicio in self._servicios:
            if servicio.identificador == codigo:
                return servicio
        return None

    def crear_reserva(self, reserva: Reserva) -> str:
        try:
            if self.buscar_cliente(reserva.cliente.identificador) is None:
                raise ReservaInvalidaError(
                    f"El cliente {reserva.cliente.identificador} no está registrado."
                )
            if self.buscar_servicio(reserva.servicio.identificador) is None:
                raise ReservaInvalidaError(
                    f"El servicio {reserva.servicio.identificador} no está registrado."
                )
            reserva.servicio.verificar_disponibilidad()
        except ErrorSoftwareFJ as error:
            self._registro.error(f"Error al crear reserva {reserva.codigo}", error)
            raise
        else:
            self._reservas.append(reserva)
            mensaje = f"Reserva creada en estado pendiente: {reserva.codigo}"
            self._registro.info(mensaje)
            return mensaje

    def confirmar_reserva(self, codigo: str, impuesto: float = 19.0, descuento: float = 0.0) -> str:
        reserva = self._obtener_reserva(codigo)
        try:
            total = reserva.confirmar(impuesto, descuento)
        except ErrorSoftwareFJ as error:
            self._registro.error(f"Confirmación fallida: {codigo}", error)
            raise
        else:
            msg = f"Reserva {codigo} confirmada. Total: ${total:.2f}"
            self._registro.info(msg)
            return msg

    def cancelar_reserva(self, codigo: str, motivo: str = "") -> str:
        reserva = self._obtener_reserva(codigo)
        try:
            reserva.cancelar(motivo)
        except ErrorSoftwareFJ as error:
            self._registro.error(f"Cancelación fallida: {codigo}", error)
            raise
        else:
            msg = f"Reserva {codigo} cancelada."
            self._registro.info(msg)
            return msg

    def procesar_reserva(self, codigo: str) -> str:
        reserva = self._obtener_reserva(codigo)
        try:
            resultado = reserva.procesar()
        except ErrorSoftwareFJ as error:
            self._registro.error(f"Procesamiento fallido: {codigo}", error)
            raise
        else:
            self._registro.info(resultado)
            return resultado

    def _obtener_reserva(self, codigo: str) -> Reserva:
        for reserva in self._reservas:
            if reserva.codigo == codigo:
                return reserva
        raise ReservaInvalidaError(f"No existe la reserva con código '{codigo}'.")

    def listar_reservas(self) -> list[str]:
        return [r.obtener_resumen() for r in self._reservas]

    def listar_clientes(self) -> list[str]:
        return [c.obtener_resumen() for c in self._clientes]

    def listar_servicios(self) -> list[str]:
        return [s.obtener_resumen() for s in self._servicios]
