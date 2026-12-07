class NodoSimple:
    """Unidad fundamental de memoria dinámica para listas simples, pilas y colas."""

    def __init__(self, dato, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente


class NodoDoble:
    """Unidad fundamental de memoria dinámica bidireccional para listas dobles."""

    def __init__(self, dato, siguiente=None, anterior=None):
        self.dato = dato
        self.siguiente = siguiente
        self.anterior = anterior