from nodos import NodoSimple, NodoDoble


class MatrizCamas:
    """Matriz bidimensional fija (N x M) inicializada con None para camas hospitalarias."""

    def __init__(self, pisos, habitaciones):
        if pisos <= 0 or habitaciones <= 0:
            raise ValueError("Las dimensiones de la matriz deben ser mayores que cero.")
        self.pisos = pisos
        self.habitaciones = habitaciones
        # Unico espacio donde se permite utilizar list de Python
        self.grid = [[None for _ in range(habitaciones)] for _ in range(pisos)]

    def _validar_coordenadas(self, piso, habitacion):
        if not (0 <= piso < self.pisos and 0 <= habitacion < self.habitaciones):
            raise IndexError(
                f"Coordenada ({piso + 1}, {habitacion + 1}) fuera de rango "
                f"(Pisos: 1..{self.pisos}, Habitaciones: 1..{self.habitaciones})."
            )

    def esta_libre(self, piso, habitacion):
        self._validar_coordenadas(piso, habitacion)
        return self.grid[piso][habitacion] is None

    def asignar_cama(self, piso, habitacion, paciente):
        self._validar_coordenadas(piso, habitacion)
        if self.grid[piso][habitacion] is not None:
            raise ValueError(
                f"La cama en Piso {piso + 1}, Habitacion {habitacion + 1} ya esta ocupada."
            )
        self.grid[piso][habitacion] = paciente
        paciente.coordenada_cama = (piso, habitacion)

    def liberar_cama(self, piso, habitacion):
        self._validar_coordenadas(piso, habitacion)
        paciente = self.grid[piso][habitacion]
        if paciente is not None:
            paciente.coordenada_cama = None
        self.grid[piso][habitacion] = None
        return paciente

    def buscar_primera_cama_libre(self):
        for p in range(self.pisos):
            for h in range(self.habitaciones):
                if self.grid[p][h] is None:
                    return (p, h)
        return None


class ColaUrgencias:
    """Cola FIFO implementada con nodos simples (enqueue, dequeue, peek, is_empty)."""

    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Underflow: la cola de urgencias esta vacia.")
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato

    def peek(self):
        if self.is_empty():
            raise IndexError("La cola de urgencias esta vacia.")
        return self.frente.dato


class PilaInsumos:
    """Pila LIFO implementada con nodos simples (push, pop, peek, is_empty)."""

    def __init__(self, capacidad_maxima=20):
        self.tope = None
        self.tamano = 0
        self.capacidad_maxima = capacidad_maxima

    def is_empty(self):
        return self.tope is None

    def is_full(self):
        return self.tamano >= self.capacidad_maxima

    def push(self, dato):
        if self.is_full():
            raise OverflowError("Overflow: la pila de insumos quirurgicos alcanzo su capacidad maxima.")
        nuevo = NodoSimple(dato, siguiente=self.tope)
        self.tope = nuevo
        self.tamano += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Underflow: la pila de insumos quirurgicos esta vacia.")
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamano -= 1
        return dato

    def peek(self):
        if self.is_empty():
            raise IndexError("La pila de insumos quirurgicos esta vacia.")
        return self.tope.dato


class ListaSimple:
    """Lista simplemente enlazada para bitacora historica de altas."""

    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def is_empty(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoSimple(dato, siguiente=self.cabeza)
        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                return actual.dato
            actual = actual.siguiente
        return None


class ListaDoble:
    """Lista doblemente enlazada para pacientes internados activos."""

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def is_empty(self):
        return self.cabeza is None

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato)
        if self.is_empty():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                dato_eliminado = actual.dato
                if actual.anterior is not None:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente is not None:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                actual.siguiente = None
                actual.anterior = None
                self.tamano -= 1
                return dato_eliminado
            actual = actual.siguiente
        return None


class ListaCircularGuardias:
    """Lista circular con enlace cerrado (ultimo.siguiente = primero) y puntero de turno."""

    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.turno_actual = None
        self.tamano = 0

    def is_empty(self):
        return self.primero is None

    def agregar_medico(self, medico):
        nuevo = NodoSimple(medico)
        if self.is_empty():
            self.primero = nuevo
            self.ultimo = nuevo
            nuevo.siguiente = nuevo
            self.turno_actual = nuevo
        else:
            nuevo.siguiente = self.primero
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo
        self.tamano += 1

    def avanzar_turno(self):
        if self.is_empty():
            raise ValueError("No hay medicos registrados en la lista circular.")
        self.turno_actual = self.turno_actual.siguiente
        return self.turno_actual.dato

    def obtener_turno_actual(self):
        if self.is_empty():
            return None
        return self.turno_actual.dato