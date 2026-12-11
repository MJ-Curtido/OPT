from functions import create_alumno, create_profesor, create_conserje, create_limpieza
import queries
# import ipdb

FILE_PATH = "PR01_Datos.xlsx"

def create_personal_view(data, type):
	personal = None

	try:
		nombre = input('Introduce tu nombre: ')
		if not nombre: raise ValueError('Debe introducir un nombre válido.')
		apellidos = input('Introduce tus apellidos: ')
		if not apellidos: raise ValueError('Debe introducir un nombre válido.')
		telefono = input('Introduce tu número de teléfono: ')
		email_personal = input('Introduce tu correo electrónico personal: ')

		if type == 'alumno' or type == 'profesor':
			grupo_actual = input('Introduce tu curso (DAW1 o DAW2): ')

		if type == 'conserje' or type == 'limpieza':
			turno = input('Introduce tu turno (mañana o tarde): ')

		if type == 'limpieza':
			zona_asignada = input('Introduce la planta de tu zona asignada (baja, 1, 2): ')

		match type:
			case 'alumno':
				personal = create_alumno(nombre, apellidos, telefono, email_personal, grupo_actual, data)
			case 'profesor':
				personal = create_profesor(nombre, apellidos, telefono, email_personal, grupo_actual, data)
			case 'conserje':
				personal = create_conserje(nombre, apellidos, telefono, email_personal, turno, data)
			case 'limpieza':
				personal = create_limpieza(nombre, apellidos, telefono, email_personal, turno, zona_asignada, data)
			case _:
				print('Personal inválido')
	except Exception as e:
		print(e)

	return personal

def main():
	data = queries.get_data(FILE_PATH)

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
					create_personal_view(data, 'alumno')
				case 2:
					create_personal_view(data, 'profesor')
				case 3:
					create_personal_view(data, 'conserje')
				case 4:
					create_personal_view(data, 'limpieza')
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
