"""
Jerarquía de servicios: clase abstracta Servicio y tres especializaciones.
Incluye polimorfismo y sobrecarga simulada de calcular_costo.
"""

from __future__ import annotations

from abc import abstractmethod

from entidad import Entidad
from excepciones import CalculoInconsistenteError, DatosInvalidosError, ServicioNoDisponibleError


class Servicio(Entidad):
    """Servicio abstracto ofrecido por Software FJ."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        tarifa_base: float,
        disponible: bool = True,
    ) -> None:
        super().__init__(codigo, nombre)
        self._tarifa_base = float(tarifa_base)
        self._disponible = bool(disponible)
        self.validar()

    @property
    def tarifa_base(self) -> float:
        return self._tarifa_base

    @property
    def disponible(self) -> bool:
        return self._disponible

    def marcar_no_disponible(self) -> None:
        self._disponible = False

    def marcar_disponible(self) -> None:
        self._disponible = True

    def validar(self) -> None:
        if not self._identificador:
            raise DatosInvalidosError("El código del servicio no puede estar vacío.")
        if len(self._nombre) < 3:
            raise DatosInvalidosError("El nombre del servicio debe tener al menos 3 caracteres.")
        if self._tarifa_base <= 0:
            raise DatosInvalidosError("La tarifa base debe ser mayor que cero.")

    def verificar_disponibilidad(self) -> None:
        if not self._disponible:
            raise ServicioNoDisponibleError(
                f"El servicio '{self._nombre}' ({self._identificador}) no está disponible."
            )

    @abstractmethod
    def describir(self) -> str:
        """Descripción detallada del servicio (polimorfismo)."""

    @abstractmethod
    def validar_parametros(self, duracion: float, **kwargs) -> None:
        """Valida parámetros específicos según el tipo de servicio."""

    def calcular_costo(
        self,
        duracion: float,
        impuesto_pct: float | None = None,
        descuento_pct: float | None = None,
    ) -> float:
        """
        Sobrecarga simulada (parámetros opcionales):
        - calcular_costo(duracion)
        - calcular_costo(duracion, impuesto_pct)
        - calcular_costo(duracion, impuesto_pct, descuento_pct)
        """
        self.verificar_disponibilidad()
        self.validar_parametros(duracion)

        subtotal = self._calcular_subtotal(duracion)
        if subtotal < 0:
            raise CalculoInconsistenteError("El subtotal no puede ser negativo.")

        if impuesto_pct is None and descuento_pct is None:
            return round(subtotal, 2)

        impuesto = float(impuesto_pct) if impuesto_pct is not None else 0.0
        descuento = float(descuento_pct) if descuento_pct is not None else 0.0

        if impuesto < 0 or impuesto > 100:
            raise CalculoInconsistenteError("El impuesto debe estar entre 0 y 100.")
        if descuento < 0 or descuento > 100:
            raise CalculoInconsistenteError("El descuento debe estar entre 0 y 100.")

        con_impuesto = subtotal * (1 + impuesto / 100.0)
        total = con_impuesto * (1 - descuento / 100.0)
        if total < 0:
            raise CalculoInconsistenteError("El costo final resultó negativo.")
        return round(total, 2)

    @abstractmethod
    def _calcular_subtotal(self, duracion: float) -> float:
        """Cálculo base antes de impuestos y descuentos."""

    def obtener_resumen(self) -> str:
        estado = "Disponible" if self._disponible else "No disponible"
        return f"Servicio[{self._identificador}] {self._nombre} | Tarifa: ${self._tarifa_base:.2f} | {estado}"


class ReservaSala(Servicio):
    """Reserva de salas de trabajo o reuniones."""

    DURACION_MAXIMA = 12

    def __init__(self, codigo: str, nombre: str, tarifa_base: float, capacidad: int) -> None:
        self._capacidad = int(capacidad)
        super().__init__(codigo, nombre, tarifa_base)

    def validar_parametros(self, duracion: float, **kwargs) -> None:
        if duracion <= 0:
            raise DatosInvalidosError("La duración de la reserva de sala debe ser mayor que cero.")
        if duracion > self.DURACION_MAXIMA:
            raise DatosInvalidosError(
                f"La reserva de sala no puede superar {self.DURACION_MAXIMA} horas."
            )
        personas = kwargs.get("personas")
        if personas is not None and int(personas) > self._capacidad:
            raise DatosInvalidosError(
                f"La sala admite máximo {self._capacidad} personas; se solicitaron {personas}."
            )

    def _calcular_subtotal(self, duracion: float) -> float:
        return self._tarifa_base * duracion

    def describir(self) -> str:
        return (
            f"Reserva de sala '{self._nombre}' | Capacidad: {self._capacidad} personas | "
            f"Tarifa/hora: ${self._tarifa_base:.2f}"
        )


class AlquilerEquipo(Servicio):
    """Alquiler de equipos tecnológicos (proyector, laptop, etc.)."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        tarifa_base: float,
        tipo_equipo: str,
        unidades: int,
    ) -> None:
        self._tipo_equipo = str(tipo_equipo).strip()
        self._unidades = int(unidades)
        super().__init__(codigo, nombre, tarifa_base)

    def validar(self) -> None:
        super().validar()
        if not self._tipo_equipo:
            raise DatosInvalidosError("Debe indicar el tipo de equipo.")
        if self._unidades <= 0:
            raise DatosInvalidosError("Las unidades disponibles deben ser mayores que cero.")

    def validar_parametros(self, duracion: float, **kwargs) -> None:
        if duracion <= 0:
            raise DatosInvalidosError("La duración del alquiler debe ser mayor que cero.")
        cantidad = int(kwargs.get("cantidad", 1))
        if cantidad <= 0:
            raise DatosInvalidosError("La cantidad de equipos debe ser al menos 1.")
        if cantidad > self._unidades:
            raise ServicioNoDisponibleError(
                f"Solo hay {self._unidades} unidad(es) de '{self._nombre}' disponibles."
            )

    def _calcular_subtotal(self, duracion: float) -> float:
        cantidad = 1
        return self._tarifa_base * duracion

    def calcular_costo(
        self,
        duracion: float,
        impuesto_pct: float | None = None,
        descuento_pct: float | None = None,
        cantidad: int = 1,
    ) -> float:
        """Sobrecarga extendida: acepta cantidad de equipos."""
        self.verificar_disponibilidad()
        self.validar_parametros(duracion, cantidad=cantidad)
        subtotal = self._tarifa_base * duracion * cantidad
        if impuesto_pct is None and descuento_pct is None:
            return round(subtotal, 2)
        impuesto = float(impuesto_pct) if impuesto_pct is not None else 0.0
        descuento = float(descuento_pct) if descuento_pct is not None else 0.0
        total = subtotal * (1 + impuesto / 100.0) * (1 - descuento / 100.0)
        return round(total, 2)

    def describir(self) -> str:
        return (
            f"Alquiler de {self._tipo_equipo}: '{self._nombre}' | "
            f"Unidades: {self._unidades} | Tarifa/día: ${self._tarifa_base:.2f}"
        )


class AsesoriaEspecializada(Servicio):
    """Asesorías técnicas o de negocio con tarifa por hora y nivel de experto."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        tarifa_base: float,
        area: str,
        nivel_experto: str,
    ) -> None:
        self._area = str(area).strip()
        self._nivel_experto = str(nivel_experto).strip().lower()
        super().__init__(codigo, nombre, tarifa_base)

    def validar_parametros(self, duracion: float, **kwargs) -> None:
        if duracion < 1:
            raise DatosInvalidosError("La asesoría requiere mínimo 1 hora.")
        if duracion > 8:
            raise DatosInvalidosError("Una sesión de asesoría no puede exceder 8 horas continuas.")

    def _calcular_subtotal(self, duracion: float) -> float:
        multiplicador = 1.0
        if self._nivel_experto == "senior":
            multiplicador = 1.35
        elif self._nivel_experto == "master":
            multiplicador = 1.6
        return self._tarifa_base * duracion * multiplicador

    def describir(self) -> str:
        return (
            f"Asesoría en {self._area} | Nivel: {self._nivel_experto} | "
            f"Tarifa/hora: ${self._tarifa_base:.2f}"
        )
