from modelos import Paciente, MedicoGuardia, InsumoQuirurgico
from estructuras import (
    MatrizCamas,
    ColaUrgencias,
    PilaInsumos,
    ListaSimple,
    ListaDoble,
    ListaCircularGuardias,
)
from ordenamiento import ordenar_burbuja, ordenar_quicksort


class SistemaHospitalRegional:
    def __init__(self):
        self.matriz_camas = MatrizCamas(pisos=3, habitaciones=3)
        self.cola_urgencias = ColaUrgencias()
        self.lista_internados = ListaDoble()
        self.lista_guardias = ListaCircularGuardias()
        self.pila_insumos = PilaInsumos(capacidad_maxima=15)
        self.bitacora_altas = ListaSimple()
        self.contador_id = 100

    def _siguiente_id(self):
        self.contador_id += 1
        return self.contador_id

    def precargar_datos(self):
        """Precarga 10 pacientes, 4 medicos en guardia circular y 6 lotes de insumos."""
        # 4 medicos en lista circular
        medicos = [
            MedicoGuardia("MED-01", "Laura Mendoza", "Urgencias"),
            MedicoGuardia("MED-02", "Carlos Rivera", "Cirugia General"),
            MedicoGuardia("MED-03", "Sofia Navarro", "Medicina Interna"),
            MedicoGuardia("MED-04", "Diego Salazar", "Traumatologia"),
        ]
        for med in medicos:
            self.lista_guardias.agregar_medico(med)

        # 6 lotes en pila LIFO de insumos quirurgicos
        insumos = [
            InsumoQuirurgico("LOT-10", "Gasas esteriles", 50),
            InsumoQuirurgico("LOT-11", "Sutura absorbible 2-0", 30),
            InsumoQuirurgico("LOT-12", "Jeringas 10ml", 120),
            InsumoQuirurgico("LOT-13", "Guantes quirurgicos M", 80),
            InsumoQuirurgico("LOT-14", "Solucion fisiologica 1L", 45),
            InsumoQuirurgico("LOT-15", "Kit de intubacion", 12),
        ]
        for ins in insumos:
            self.pila_insumos.push(ins)

        # 10 pacientes en total:
        # - 4 en cola de urgencias
        # - 4 internados (ocupando matriz y lista doble)
        # - 2 en bitacora de altas (lista simple)
        p1 = Paciente(101, "Ana Torres", 34, 1, "Dolor toracico agudo", dias_internado=0)
        p2 = Paciente(102, "Luis Gomez", 58, 2, "Fractura de radio", dias_internado=0)
        p3 = Paciente(103, "Maria Ruiz", 22, 3, "Crisis asmatica", dias_internado=0)
        p4 = Paciente(104, "Jorge Diaz", 45, 4, "Esguince de tobillo", dias_internado=0)

        self.cola_urgencias.enqueue(p1)
        self.cola_urgencias.enqueue(p2)
        self.cola_urgencias.enqueue(p3)
        self.cola_urgencias.enqueue(p4)

        p5 = Paciente(105, "Elena Cruz", 67, 1, "Neumonia grave", dias_internado=5)
        p6 = Paciente(106, "Pedro Morales", 29, 2, "Apendicitis post-op", dias_internado=2)
        p7 = Paciente(107, "Carmen Vega", 52, 3, "Deshidratacion severa", dias_internado=4)
        p8 = Paciente(108, "Raul Ortega", 71, 1, "Insuficiencia renal", dias_internado=7)

        self.matriz_camas.asignar_cama(0, 0, p5)
        self.lista_internados.insertar_final(p5)

        self.matriz_camas.asignar_cama(0, 1, p6)
        self.lista_internados.insertar_final(p6)

        self.matriz_camas.asignar_cama(1, 0, p7)
        self.lista_internados.insertar_final(p7)

        self.matriz_camas.asignar_cama(2, 2, p8)
        self.lista_internados.insertar_final(p8)

        p9 = Paciente(109, "Lucia Herrera", 19, 3, "Gastritis aguda", dias_internado=1)
        p10 = Paciente(110, "Mateo Silva", 41, 2, "Colecistitis", dias_internado=3)

        self.bitacora_altas.insertar_final(p9)
        self.bitacora_altas.insertar_final(p10)

        self.contador_id = 110

    def registrar_urgencia(self):
        nombre = input("Nombre del paciente: ").strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacio.")
        edad = int(input("Edad: ").strip())
        prioridad = int(input("Prioridad (1=Critica, 2=Alta, 3=Media, 4=Baja): ").strip())
        if prioridad not in (1, 2, 3, 4):
            raise ValueError("La prioridad debe estar entre 1 y 4.")
        diagnostico = input("Diagnostico inicial: ").strip()
        if not diagnostico:
            raise ValueError("El diagnostico no puede estar vacio.")

        paciente = Paciente(
            id_paciente=self._siguiente_id(),
            nombre=nombre,
            edad=edad,
            prioridad=prioridad,
            diagnostico=diagnostico,
            dias_internado=0,
        )
        self.cola_urgencias.enqueue(paciente)
        print(f"\n[OK] Paciente agregado a cola de urgencias: {paciente}")

    def internar_desde_urgencias(self):
        if self.cola_urgencias.is_empty():
            raise IndexError("No hay pacientes en la cola de urgencias.")

        cama = self.matriz_camas.buscar_primera_cama_libre()
        if cama is None:
            raise OverflowError("No hay camas disponibles en la matriz del hospital.")

        paciente = self.cola_urgencias.dequeue()
        paciente.dias_internado = 1
        piso, hab = cama
        self.matriz_camas.asignar_cama(piso, hab, paciente)
        self.lista_internados.insertar_final(paciente)
        print(f"\n[OK] Paciente internado en Piso {piso + 1}, Hab {hab + 1}: {paciente}")

    def dar_alta_paciente(self):
        if self.lista_internados.is_empty():
            raise ValueError("No hay pacientes internados activos.")

        id_pac = int(input("Ingrese el ID del paciente a dar de alta: ").strip())
        eliminado = self.lista_internados.eliminar_por_id(id_pac)
        if eliminado is None:
            raise ValueError(f"No se encontro un paciente internado con ID {id_pac}.")

        if eliminado.coordenada_cama is not None:
            p, h = eliminado.coordenada_cama
            self.matriz_camas.liberar_cama(p, h)

        self.bitacora_altas.insertar_final(eliminado)
        print(f"\n[OK] Alta registrada y enviada a bitacora historica: {eliminado}")

    def mostrar_matriz_camas(self):
        print("\n=== MATRIZ DE CAMAS (PISOS x HABITACIONES) ===")
        for p in range(self.matriz_camas.pisos):
            fila_str = f"Piso {p + 1}: "
            for h in range(self.matriz_camas.habitaciones):
                ocupante = self.matriz_camas.grid[p][h]
                if ocupante is None:
                    celda = f"[H{h + 1}: LIBRE      ]"
                else:
                    celda = f"[H{h + 1}: ID {ocupante.id_paciente} P{ocupante.prioridad}]"
                fila_str += celda + "  "
            print(fila_str)

    def mostrar_internados_bidireccional(self):
        print("\n=== LISTA DOBLE: PACIENTES INTERNADOS ===")
        if self.lista_internados.is_empty():
            print("Sin pacientes internados.")
            return

        print("-- Recorrido adelante (cabeza -> cola) --")
        actual = self.lista_internados.cabeza
        while actual is not None:
            print("  ->", actual.dato)
            actual = actual.siguiente

        print("-- Recorrido atras (cola -> cabeza) --")
        actual = self.lista_internados.cola
        while actual is not None:
            print("  <-", actual.dato)
            actual = actual.anterior

    def mostrar_cola_urgencias(self):
        print("\n=== COLA DE URGENCIAS (FIFO) ===")
        if self.cola_urgencias.is_empty():
            print("Cola vacia.")
            return
        print("Proximo en atender (peek):", self.cola_urgencias.peek())
        actual = self.cola_urgencias.frente
        pos = 1
        while actual is not None:
            print(f"  {pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1

    def gestionar_pila_insumos(self):
        print("\n1. Ver insumo en tope (peek)")
        print("2. Retirar insumo de tope (pop)")
        print("3. Agregar nuevo lote de insumo (push)")
        op = input("Seleccione opcion: ").strip()

        if op == "1":
            print("Tope actual:", self.pila_insumos.peek())
        elif op == "2":
            retirado = self.pila_insumos.pop()
            print("Insumo retirado:", retirado)
        elif op == "3":
            lote = input("Codigo de lote: ").strip()
            nombre = input("Nombre del insumo: ").strip()
            cantidad = int(input("Cantidad: ").strip())
            nuevo = InsumoQuirurgico(lote, nombre, cantidad)
            self.pila_insumos.push(nuevo)
            print("Lote agregado a la pila:", nuevo)
        else:
            print("Opcion no valida.")

    def gestionar_guardias_circulares(self):
        print("\n=== LISTA CIRCULAR DE GUARDIAS MEDICAS ===")
        if self.lista_guardias.is_empty():
            print("No hay medicos registrados.")
            return

        actual = self.lista_guardias.turno_actual
        print(f"Medico de turno actual: {actual.dato}")

        print("Ciclo completo desde el turno actual (sin ciclo infinito):")
        inicio = self.lista_guardias.turno_actual
        cursor = inicio
        pasos = 0
        while cursor is not None and pasos < self.lista_guardias.tamano:
            marca = " <-- TURNO ACTUAL" if cursor is self.lista_guardias.turno_actual else ""
            print(f"  * {cursor.dato}{marca}")
            cursor = cursor.siguiente
            pasos += 1

        rotar = input("Desea avanzar al siguiente medico de guardia? (s/n): ").strip().lower()
        if rotar == "s":
            siguiente_med = self.lista_guardias.avanzar_turno()
            print(f"Nuevo medico de turno: {siguiente_med}")

    def generar_reporte_ordenado(self):
        print("\n=== REPORTE ORDENADO (SIN .sort() / sorted()) ===")
        print("Estructura origen: 1) Internados (Lista Doble)  2) Bitacora Altas (Lista Simple)")
        est_op = input("Seleccione estructura (1/2): ").strip()
        origen = self.lista_internados if est_op == "1" else self.bitacora_altas

        if origen.is_empty():
            print("La estructura seleccionada esta vacia.")
            return

        print("Algoritmo: 1) Quicksort  2) Burbuja")
        alg_op = input("Seleccione algoritmo (1/2): ").strip()

        print("Criterio: 1) Prioridad  2) ID  3) Antiguedad (dias internado)")
        crit_op = input("Seleccione criterio (1/2/3): ").strip()

        criterio_map = {"1": "prioridad", "2": "id", "3": "antiguedad"}
        criterio = criterio_map.get(crit_op, "id")

        if alg_op == "2":
            ordenada = ordenar_burbuja(origen, criterio=criterio)
            alg_nombre = "Burbuja"
        else:
            ordenada = ordenar_quicksort(origen, criterio=criterio)
            alg_nombre = "Quicksort"

        print(f"\n--- Reporte ({alg_nombre} por '{criterio}') ---")
        actual = ordenada.cabeza
        idx = 1
        while actual is not None:
            print(f"  {idx}. {actual.dato}")
            actual = actual.siguiente
            idx += 1

    def menu(self):
        self.precargar_datos()
        print("Sistema Hospital Regional inicializado con 10 pacientes precargados.")

        while True:
            print("\n================ HOSPITAL REGIONAL ================")
            print("1. Registrar paciente en Cola de Urgencias")
            print("2. Internar siguiente paciente (Cola -> Matriz + Lista Doble)")
            print("3. Dar de alta a paciente (Lista Doble -> Liberar Matriz -> Lista Simple)")
            print("4. Ver Matriz de Camas")
            print("5. Ver Lista Doble de Internados (ida y vuelta)")
            print("6. Ver Cola de Urgencias")
            print("7. Gestionar Pila de Insumos Quirurgicos (push/pop/peek)")
            print("8. Gestionar Lista Circular de Guardias Medicas")
            print("9. Generar Reporte Ordenado (Quicksort / Burbuja)")
            print("0. Salir")
            opcion = input("Elija una opcion: ").strip()

            try:
                if opcion == "1":
                    self.registrar_urgencia()
                elif opcion == "2":
                    self.internar_desde_urgencias()
                elif opcion == "3":
                    self.dar_alta_paciente()
                elif opcion == "4":
                    self.mostrar_matriz_camas()
                elif opcion == "5":
                    self.mostrar_internados_bidireccional()
                elif opcion == "6":
                    self.mostrar_cola_urgencias()
                elif opcion == "7":
                    self.gestionar_pila_insumos()
                elif opcion == "8":
                    self.gestionar_guardias_circulares()
                elif opcion == "9":
                    self.generar_reporte_ordenado()
                elif opcion == "0":
                    print("Cerrando sistema del Hospital Regional...")
                    break
                else:
                    print("Opcion no valida. Intente de nuevo.")
            except (ValueError, IndexError, OverflowError) as exc:
                print(f"[Error controlado]: {exc}")
            except Exception as exc:
                print(f"[Error inesperado]: {exc}")


if __name__ == "__main__":
    app = SistemaHospitalRegional()
    app.menu()