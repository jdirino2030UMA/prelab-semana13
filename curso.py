class Curso:
    def __init__(self, titulo, nivel):
        self.titulo = titulo
        self.nivel = nivel
        self._inscritos = []

    def inscribir(self, nombre_estudiante):
        nombre = nombre_estudiante.strip()
        if nombre == "":
            print("Error: el nombre no puede estar vacio")
            return False
        if nombre in self._inscritos:
            print(f"Error: {nombre} ya esta inscrito en {self.titulo}")
            return False
        self._inscritos.append(nombre)
        return True

    def obtener_inscritos(self):
        return self._inscritos.copy()

    def resumen(self):
        return f"{self.titulo} ({self.nivel}) - {len(self._inscritos)} inscritos"
