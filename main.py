from tipos_curso import CursoGrabado, CursoEnVivo

python = CursoGrabado("Python desde cero", "principiante")
web = CursoEnVivo("Desarrollo web", "intermedio", "Lunes 6pm", "Zoom", 2)

# inscripciones normales
python.inscribir("Ana")
python.inscribir("Luis")
web.inscribir("Maria")
web.inscribir("Pedro")

# pruebas de errores
python.inscribir("Ana")    # duplicado
python.inscribir("   ")    # nombre vacio
web.inscribir("Carlos")    # supera el cupo

print("Inscritos en Python:", python.obtener_inscritos())

# polimorfismo: no pregunto el tipo
cursos = [python, web]
for c in cursos:
    print(c.resumen())

# filtrado
principiantes = [c for c in cursos if c.nivel == "principiante"]
print("Cursos de nivel principiante:", len(principiantes))
