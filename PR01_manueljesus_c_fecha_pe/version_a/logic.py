import pandas as pd
from functions import create_alumn
from datetime import date
# import ipdb

FILE_PATH = "PR01_Datos.xlsx"

def create_alumn_view(data):
	email = input('Introduce tu correo electrónico: ')
	course = input('Introduce tu curso (DAW1 o DAW2): ')
	id = f'ALU{course[len(course) - 1]}{len(filter(lambda a: a.get('grupo_actual') == course, data.get('Alumnos'))):02d}'
	date_registered = date.today()
	# TODO: seguir pidiendo los datos necesarios y mandarselo a la función de functions para que haga lo que sea

def main():
	data = {}

	with pd.ExcelFile(FILE_PATH) as xls:
		for sheet in xls.sheet_names:
			df = pd.read_excel(xls, sheet_name=sheet)
			df = df.fillna("")

			data[sheet] = df.to_dict(orient="records") # Diccionario con array de diccionarios

	while True:
		alerts = []

		print("====================================================================")
		print("SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW")
		print("====================================================================")
		# TODO: Hacer el control de errores mostrando solo si hay errores
		# print("[!] ALERTAS Y ESTADO DEL CENTRO:")
		# print("\t[!] ALERTA: Faltan alumnos en DAW1 (Actual: 8 / Mínimo: 10).")
		# print("\t[!] ALERTA: Faltan alumnos en DAW2 (Actual: 8 / Mínimo: 10).")
		# print("====================================================================")
		print("1. Alta de Alumno")
		print("2. Alta de Profesor")
		print("3. Alta de Conserje")
		print("4. Alta de Personal de Limpieza")
		print("5. Baja de Alumno")
		print("6. Baja de Profesor")
		print("7. Baja de Conserje")
		print("8. Baja de Personal de Limpieza")
		print("9. Cambiar Turno (Conserjería / Limpieza)")
		print("10. Cambiar Zona Asignada (Personal de Limpieza)")
		print("11. Asignar Profesor a Asignatura")
		print("12. Introducir / Modificar Nota Individual")
		print("13. Introducción Masiva de Notas por Grupo")
		print("14. Imprimir Expediente de Alumno")
		print("15. Guardar Cambios y Salir")
		print("====================================================================")

		try:
			option = int(input("Seleccione una opción: "))
			if option < 1 or option > 15: raise ValueError("Opción no válida.")

			match option:
				case 1:
					create_alumn_view(data)
				case 2:
					pass
				case 3:
					pass
				case 4:
					pass
				case 5:
					pass
				case 6:
					pass
				case 7:
					pass
				case 8:
					pass
				case 9:
					pass
				case 10:
					pass
				case 11:
					pass
				case 12:
					pass
				case 13:
					pass
				case 14:
					pass
				case 15:
					print('Hasta luego!!')
					break
				case _:
					print("Opción no válida.")
		except Exception as e:
			print(e)
if __name__ == '__main__':
	main()
