"""
Registro de eventos y errores en archivo de logs (sin base de datos).
"""

from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path


class RegistroEventos:
    """Gestiona escritura segura en archivo de logs con bloques try/except/finally."""

    def __init__(self, ruta_archivo: str | None = None) -> None:
        base = Path(__file__).resolve().parent
        carpeta_logs = base / "logs"
        carpeta_logs.mkdir(exist_ok=True)
        self._ruta = Path(ruta_archivo) if ruta_archivo else carpeta_logs / "software_fj.log"
        self._manejador = None

    def registrar(self, nivel: str, mensaje: str) -> None:
        """Registra un mensaje; nunca interrumpe la aplicación principal."""
        linea = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] [{nivel}] {mensaje}\n"
        try:
            self._manejador = open(self._ruta, "a", encoding="utf-8")
            self._manejador.write(linea)
        except OSError as error_sistema:
            try:
                ruta_respaldo = self._ruta.parent / "software_fj_respaldo.log"
                with open(ruta_respaldo, "a", encoding="utf-8") as respaldo:
                    respaldo.write(linea)
            except OSError:
                print(f"No fue posible escribir en log: {error_sistema}")
        else:
            pass
        finally:
            if self._manejador is not None:
                try:
                    self._manejador.close()
                except OSError:
                    pass
                self._manejador = None

    def info(self, mensaje: str) -> None:
        self.registrar("INFO", mensaje)

    def advertencia(self, mensaje: str) -> None:
        self.registrar("WARN", mensaje)

    def error(self, mensaje: str, excepcion: Exception | None = None) -> None:
        detalle = mensaje
        if excepcion is not None:
            detalle = f"{mensaje} | Tipo: {type(excepcion).__name__} | Detalle: {excepcion}"
        self.registrar("ERROR", detalle)

    @property
    def ruta(self) -> Path:
        return self._ruta
