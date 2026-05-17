"""
Sistema Integral de Gestión de Clientes, Servicios y Reservas
Empresa: Software FJ
Curso: Programación 213023 - Fase 4 (manejo avanzado de excepciones)

Ejecutar: python main.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Permite importar módulos del mismo directorio
sys.path.insert(0, str(Path(__file__).resolve().parent))

from cliente import Cliente
from excepciones import ErrorSoftwareFJ
from gestor import GestorSoftwareFJ
from registro_logs import RegistroEventos
from reserva import Reserva
from servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


def ejecutar_operacion(numero: int, descripcion: str, funcion) -> None:
    """Ejecuta una operación aislada; ante error el sistema continúa."""
    print(f"\n{'=' * 60}")
    print(f"Operación {numero}: {descripcion}")
    print("-" * 60)
    try:
        resultado = funcion()
    except ErrorSoftwareFJ as error:
        print(f"[CONTROLADO] {type(error).__name__}: {error}")
        if error.__cause__:
            print(f"  Causa original: {type(error.__cause__).__name__}: {error.__cause__}")
    except Exception as error:
        print(f"[INESPERADO] {type(error).__name__}: {error}")
    else:
        if resultado is not None:
            print(f"[OK] {resultado}")
    finally:
        print("La aplicación continúa en ejecución.")


def construir_datos_iniciales(gestor: GestorSoftwareFJ) -> None:
    """Carga servicios base disponibles en el gestor."""
    servicios = [
        ReservaSala("SRV-01", "Sala Innovación", 45000.0, capacidad=12),
        AlquilerEquipo("SRV-02", "Proyector 4K", 80000.0, "Audiovisual", unidades=3),
        AsesoriaEspecializada(
            "SRV-03", "Consultoría Cloud", 120000.0, "Tecnología", "senior"
        ),
    ]
    for servicio in servicios:
        try:
            gestor.registrar_servicio(servicio)
        except ErrorSoftwareFJ:
            pass


def main() -> None:
    registro = RegistroEventos()
    gestor = GestorSoftwareFJ(registro)
    construir_datos_iniciales(gestor)

    print("=" * 60)
    print("  SOFTWARE FJ - Sistema Integral de Gestión")
    print("  Simulación de operaciones con manejo de excepciones")
    print("=" * 60)
    print(f"Archivo de logs: {registro.ruta}")

    # 1. Registro válido de cliente
    ejecutar_operacion(
        1,
        "Registrar cliente válido",
        lambda: gestor.registrar_cliente(
            Cliente("CLI-001", "Ana María López", "ana.lopez@correo.com", "+573001112233")
        ),
    )

    # 2. Registro inválido (email incorrecto)
    ejecutar_operacion(
        2,
        "Registrar cliente con email inválido",
        lambda: gestor.registrar_cliente(
            Cliente("CLI-002", "Pedro Ruiz", "correo-sin-arroba", "+573004445566")
        ),
    )

    # 3. Segundo cliente válido
    ejecutar_operacion(
        3,
        "Registrar segundo cliente válido",
        lambda: gestor.registrar_cliente(
            Cliente("CLI-003", "Carlos Méndez", "carlos.mendez@unad.edu.co", "3007778899")
        ),
    )

    # 4. Servicio inválido (tarifa negativa)
    ejecutar_operacion(
        4,
        "Crear servicio con tarifa inválida",
        lambda: gestor.registrar_servicio(
            ReservaSala("SRV-99", "Sala Temporal", -100.0, capacidad=5)
        ),
    )

    # 5. Reserva exitosa de sala
    def op5():
        cliente = gestor.buscar_cliente("CLI-001")
        servicio = gestor.buscar_servicio("SRV-01")
        reserva = Reserva("RES-001", cliente, servicio, duracion=3)
        reserva.asignar_parametros_extra(personas=8)
        gestor.crear_reserva(reserva)
        gestor.confirmar_reserva("RES-001", impuesto=19, descuento=5)
        return gestor.procesar_reserva("RES-001")

    ejecutar_operacion(5, "Reserva de sala exitosa (crear, confirmar, procesar)", op5)

    # 6. Reserva fallida: duración excesiva en sala
    def op6():
        cliente = gestor.buscar_cliente("CLI-003")
        servicio = gestor.buscar_servicio("SRV-01")
        reserva = Reserva("RES-002", cliente, servicio, duracion=15)
        gestor.crear_reserva(reserva)
        return gestor.confirmar_reserva("RES-002")

    ejecutar_operacion(6, "Reserva fallida por duración inválida en sala", op6)

    # 7. Alquiler de equipo con sobrecarga (cantidad + impuesto)
    def op7():
        cliente = gestor.buscar_cliente("CLI-003")
        servicio = gestor.buscar_servicio("SRV-02")
        reserva = Reserva("RES-003", cliente, servicio, duracion=2)
        reserva.asignar_parametros_extra(cantidad=2)
        gestor.crear_reserva(reserva)
        return gestor.confirmar_reserva("RES-003", impuesto=19, descuento=0)

    ejecutar_operacion(7, "Alquiler de equipo exitoso con cantidad múltiple", op7)

    # 8. Alquiler fallido: cantidad superior a unidades
    def op8():
        cliente = gestor.buscar_cliente("CLI-001")
        servicio = gestor.buscar_servicio("SRV-02")
        reserva = Reserva("RES-004", cliente, servicio, duracion=1)
        reserva.asignar_parametros_extra(cantidad=10)
        gestor.crear_reserva(reserva)
        return gestor.confirmar_reserva("RES-004")

    ejecutar_operacion(8, "Alquiler fallido por exceder unidades disponibles", op8)

    # 9. Asesoría con cálculo e impuesto (sobrecarga de costos)
    def op9():
        cliente = gestor.buscar_cliente("CLI-001")
        servicio = gestor.buscar_servicio("SRV-03")
        costo_simple = servicio.calcular_costo(2)
        costo_con_impuesto = servicio.calcular_costo(2, 19)
        costo_completo = servicio.calcular_costo(2, 19, 10)
        reserva = Reserva("RES-005", cliente, servicio, duracion=2)
        gestor.crear_reserva(reserva)
        gestor.confirmar_reserva("RES-005", impuesto=19, descuento=10)
        return (
            f"Costos: simple=${costo_simple}, +IVA=${costo_con_impuesto}, "
            f"completo=${costo_completo}"
        )

    ejecutar_operacion(9, "Asesoría con métodos de costo sobrecargados", op9)

    # 10. Cancelar reserva y luego intentar procesarla
    def op10():
        gestor.cancelar_reserva("RES-005", motivo="Cliente reprogramó")
        return gestor.procesar_reserva("RES-005")

    ejecutar_operacion(10, "Operación no permitida: procesar reserva cancelada", op10)

    # 11. Servicio no disponible
    def op11():
        servicio = gestor.buscar_servicio("SRV-03")
        servicio.marcar_no_disponible()
        cliente = gestor.buscar_cliente("CLI-003")
        reserva = Reserva("RES-006", cliente, servicio, duracion=1)
        gestor.crear_reserva(reserva)
        return gestor.confirmar_reserva("RES-006")

    ejecutar_operacion(11, "Reserva fallida: servicio marcado como no disponible", op11)

    # 12. Parámetros faltantes al actualizar contacto
    def op12():
        cliente = gestor.buscar_cliente("CLI-001")
        return cliente.actualizar_contacto()

    ejecutar_operacion(12, "Error por parámetros faltantes en actualización de cliente", op12)

    # Resumen final
    print("\n" + "=" * 60)
    print("RESUMEN FINAL DEL SISTEMA")
    print("=" * 60)
    print("\n--- Clientes ---")
    for linea in gestor.listar_clientes():
        print(linea)
    print("\n--- Servicios ---")
    for linea in gestor.listar_servicios():
        print(linea)
    print("\n--- Reservas ---")
    for linea in gestor.listar_reservas():
        print(linea)
    print(f"\nRevise el archivo de logs: {registro.ruta}")
    print("Simulación finalizada. El sistema permaneció estable durante todas las operaciones.")


if __name__ == "__main__":
    main()
