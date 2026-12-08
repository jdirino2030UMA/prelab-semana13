from curso import Curso


class CursoGrabado(Curso):
    # usa el constructor heredado de Curso
    def resumen(self):
        return super().resumen() + " | Grabado: avanzas a tu ritmo, sin horario fijo"


class CursoEnVivo(Curso):
    def __init__(self, titulo, nivel, horario, plataforma, cupo_max):
        super().__init__(titulo, nivel)
        self.horario = horario
        self.plataforma = plataforma
        self.cupo_max = cupo_max

    def inscribir(self, nombre_estudiante):
        if len(self._inscritos) >= self.cupo_max:
            print(f"Error: {self.titulo} ya no tiene cupo")
            return False
        return super().inscribir(nombre_estudiante)

    def resumen(self):
        return super().resumen() + f" | En vivo: {self.horario} por {self.plataforma}, cupo {self.cupo_max}"
