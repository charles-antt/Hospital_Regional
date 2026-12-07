class Paciente:
    """Representa a un paciente dentro del flujo operativo del Hospital Regional."""

    def __init__(
        self,
        id_paciente,
        nombre,
        edad,
        prioridad,
        diagnostico,
        dias_internado=0,
        coordenada_cama=None,
    ):
        self.id_paciente = id_paciente
        self.nombre = nombre
        self.edad = edad
        # Prioridad: 1 = Critica, 2 = Alta, 3 = Media, 4 = Baja
        self.prioridad = prioridad
        self.diagnostico = diagnostico
        self.dias_internado = dias_internado
        self.coordenada_cama = coordenada_cama  # Tupla (piso, habitacion) o None

    def __str__(self):
        cama_str = (
            f"Piso {self.coordenada_cama[0] + 1}-Hab {self.coordenada_cama[1] + 1}"
            if self.coordenada_cama is not None
            else "Sin cama"
        )
        return (
            f"[ID: {self.id_paciente}] {self.nombre} | Edad: {self.edad} | "
            f"Prioridad: {self.prioridad} | Dias: {self.dias_internado} | "
            f"Dx: {self.diagnostico} | {cama_str}"
        )


class MedicoGuardia:
    """Representa un medico asignado al rol rotativo de guardias."""

    def __init__(self, codigo_medico, nombre, especialidad):
        self.codigo_medico = codigo_medico
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"({self.codigo_medico}) Dr/a. {self.nombre} - {self.especialidad}"


class InsumoQuirurgico:
    """Representa un lote o insumo apilable en el almacen quirurgico."""

    def __init__(self, codigo_lote, nombre_insumo, cantidad):
        self.codigo_lote = codigo_lote
        self.nombre_insumo = nombre_insumo
        self.cantidad = cantidad

    def __str__(self):
        return f"Lote {self.codigo_lote}: {self.nombre_insumo} (x{self.cantidad})"