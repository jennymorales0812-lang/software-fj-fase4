"""
Clase Cliente con encapsulación y validaciones robustas.
"""

from __future__ import annotations

import re

from entidad import Entidad
from excepciones import DatosInvalidosError, ParametrosFaltantesError


class Cliente(Entidad):
    """Representa un cliente de Software FJ con datos personales protegidos."""

    _PATRON_EMAIL = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    _PATRON_TELEFONO = re.compile(r"^\+?\d{7,15}$")

    def __init__(self, identificador: str, nombre: str, email: str, telefono: str) -> None:
        super().__init__(identificador, nombre)
        self._email = str(email).strip().lower()
        self._telefono = str(telefono).strip()
        self.validar()

    @property
    def email(self) -> str:
        return self._email

    @property
    def telefono(self) -> str:
        return self._telefono

    def actualizar_contacto(self, email: str | None = None, telefono: str | None = None) -> None:
        """Actualiza datos de contacto con validación previa."""
        if email is None and telefono is None:
            raise ParametrosFaltantesError("Debe indicar al menos email o teléfono para actualizar.")
        if email is not None:
            self._email = str(email).strip().lower()
        if telefono is not None:
            self._telefono = str(telefono).strip()
        self.validar()

    def validar(self) -> None:
        if not self._identificador:
            raise DatosInvalidosError("El identificador del cliente no puede estar vacío.")
        if len(self._nombre) < 3:
            raise DatosInvalidosError("El nombre del cliente debe tener al menos 3 caracteres.")
        if not self._PATRON_EMAIL.match(self._email):
            raise DatosInvalidosError(f"Email inválido: {self._email}")
        if not self._PATRON_TELEFONO.match(self._telefono):
            raise DatosInvalidosError(f"Teléfono inválido: {self._telefono}")

    def obtener_resumen(self) -> str:
        return (
            f"Cliente[{self._identificador}] {self._nombre} | "
            f"Email: {self._email} | Tel: {self._telefono}"
        )
