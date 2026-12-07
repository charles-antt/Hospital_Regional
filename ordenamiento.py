from nodos import NodoSimple


def _obtener_clave(paciente, criterio):
    if criterio == "prioridad":
        return (paciente.prioridad, paciente.id_paciente)
    if criterio == "id":
        return paciente.id_paciente
    if criterio == "antiguedad":
        # Mayor antiguedad de internacion primero
        return (-paciente.dias_internado, paciente.id_paciente)
    raise ValueError(f"Criterio de ordenamiento no valido: '{criterio}'.")


def _clonar_como_lista_simple(nodos_fuente):
    """Recibe una ListaSimple o ListaDoble y devuelve una nueva ListaSimple con los mismos datos."""
    resultado = _ListaSimpleOrdenada()
    actual = nodos_fuente.cabeza
    while actual is not None:
        resultado.insertar_final(actual.dato)
        actual = actual.siguiente
    return resultado


class _ListaSimpleOrdenada:
    """Helper interno basado en NodoSimple para devolver resultados ordenados sin usar list."""

    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        self.tamano += 1


def ordenar_burbuja(estructura_enlazada, criterio="id"):
    """Algoritmo 1: Ordenamiento Burbuja (Bubble Sort) sobre nodos enlazados."""
    lista = _clonar_como_lista_simple(estructura_enlazada)
    if lista.cabeza is None or lista.cabeza.siguiente is None:
        return lista

    intercambiado = True
    while intercambiado:
        intercambiado = False
        actual = lista.cabeza
        while actual.siguiente is not None:
            clave_a = _obtener_clave(actual.dato, criterio)
            clave_b = _obtener_clave(actual.siguiente.dato, criterio)
            if clave_a > clave_b:
                actual.dato, actual.siguiente.dato = actual.siguiente.dato, actual.dato
                intercambiado = True
            actual = actual.siguiente
    return lista


def _particionar_nodos(cabeza, cola, criterio):
    pivote = cola.dato
    clave_pivote = _obtener_clave(pivote, criterio)

    # Usamos dos listas temporales de NodoSimple (menores/iguales y mayores)
    menores_head = None
    menores_tail = None
    mayores_head = None
    mayores_tail = None

    actual = cabeza
    while actual is not None:
        siguiente_nodo = actual.siguiente
        actual.siguiente = None
        if _obtener_clave(actual.dato, criterio) <= clave_pivote:
            if menores_head is None:
                menores_head = actual
                menores_tail = actual
            else:
                menores_tail.siguiente = actual
                menores_tail = actual
        else:
            if mayores_head is None:
                mayores_head = actual
                mayores_tail = actual
            else:
                mayores_tail.siguiente = actual
                mayores_tail = actual
        actual = siguiente_nodo

    return menores_head, menores_tail, mayores_head, mayores_tail


def _quicksort_nodos(cabeza, criterio):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza, cabeza

    # Encontrar el ultimo nodo (pivote)
    cola = cabeza
    while cola.siguiente is not None:
        cola = cola.siguiente

    pivote_dato = cola.dato
    clave_pivote = _obtener_clave(pivote_dato, criterio)

    # Separar todos los nodos excepto el pivote en dos cadenas
    menores_head = None
    menores_tail = None
    mayores_head = None
    mayores_tail = None

    actual = cabeza
    while actual is not cola:
        siguiente_nodo = actual.siguiente
        actual.siguiente = None
        if _obtener_clave(actual.dato, criterio) <= clave_pivote:
            if menores_head is None:
                menores_head = actual
                menores_tail = actual
            else:
                menores_tail.siguiente = actual
                menores_tail = actual
        else:
            if mayores_head is None:
                mayores_head = actual
                mayores_tail = actual
            else:
                mayores_tail.siguiente = actual
                mayores_tail = actual
        actual = siguiente_nodo

    # Limpiar el nodo pivote
    cola.siguiente = None

    izq_head, izq_tail = _quicksort_nodos(menores_head, criterio)
    der_head, der_tail = _quicksort_nodos(mayores_head, criterio)

    # Ensamblar izquierda -> pivote -> derecha
    resultado_head = None
    resultado_tail = None

    if izq_head is not None:
        resultado_head = izq_head
        resultado_tail = izq_tail

    if resultado_head is None:
        resultado_head = cola
        resultado_tail = cola
    else:
        resultado_tail.siguiente = cola
        resultado_tail = cola

    if der_head is not None:
        resultado_tail.siguiente = der_head
        resultado_tail = der_tail

    return resultado_head, resultado_tail


def ordenar_quicksort(estructura_enlazada, criterio="prioridad"):
    """Algoritmo 2: Quicksort sobre nodos enlazados sin usar arreglos dinamicos."""
    lista = _clonar_como_lista_simple(estructura_enlazada)
    if lista.cabeza is None or lista.cabeza.siguiente is None:
        return lista
    lista.cabeza, _ = _quicksort_nodos(lista.cabeza, criterio)
    return lista