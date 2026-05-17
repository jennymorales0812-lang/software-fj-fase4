"""
Excepciones personalizadas del Sistema Integral Software FJ.
Permiten clasificar errores de negocio y facilitar el encadenamiento (raise ... from ...).
"""


class ErrorSoftwareFJ(Exception):
    """Excepción base para todos los errores del sistema."""

    def __init__(self, mensaje: str, codigo: str = "ERR-GEN") -> None:
        self.codigo = codigo
        super().__init__(mensaje)


class DatosInvalidosError(ErrorSoftwareFJ):
    """Datos de entrada que no cumplen las reglas de validación."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje, codigo="ERR-DATOS")


class ParametrosFaltantesError(ErrorSoftwareFJ):
    """Faltan parámetros obligatorios para ejecutar una operación."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje, codigo="ERR-PARAM")


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    """El servicio solicitado no está disponible o no existe."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje, codigo="ERR-SERV")


class ReservaInvalidaError(ErrorSoftwareFJ):
    """La reserva no puede crearse o procesarse por reglas de negocio."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje, codigo="ERR-RES")


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    """Transición de estado o acción no permitida."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje, codigo="ERR-OP")


class CalculoInconsistenteError(ErrorSoftwareFJ):
    """Resultado de cálculo incoherente (duración, tarifas, totales)."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje, codigo="ERR-CALC")
