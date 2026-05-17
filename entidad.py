"""
Clase abstracta que representa entidades generales del sistema Software FJ.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Entidad(ABC):
    """Base abstracta: define contrato común de identificación y validación."""

    def __init__(self, identificador: str, nombre: str) -> None:
        self._identificador = str(identificador).strip()
        self._nombre = str(nombre).strip()

    @property
    def identificador(self) -> str:
        return self._identificador

    @property
    def nombre(self) -> str:
        return self._nombre

    @abstractmethod
    def validar(self) -> None:
        """Valida la entidad; lanza excepción si los datos son inválidos."""

    @abstractmethod
    def obtener_resumen(self) -> str:
        """Devuelve representación textual de la entidad."""

    def __str__(self) -> str:
        return self.obtener_resumen()
