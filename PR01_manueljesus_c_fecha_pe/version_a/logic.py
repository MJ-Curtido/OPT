from functions import create_alumno, create_profesor, create_conserje, create_limpieza, baja_personal, cambiar_turno, cambiar_zona, asignar_asignatura_profesor
import queries
import pandas as pd
# import ipdb

FILE_PATH = "PR01_Datos.xlsx"

def create_personal_view(data:dict, sheet_name:str):
	personal = None

	try:
		nombre = input('Introduce tu nombre: ')
		if not nombre: raise ValueError('Debe introducir un nombre válido.')
		apellidos = input('Introduce tus apellidos: ')
		if not apellidos: raise ValueError('Debe introducir un nombre válido.')
		telefono = input('Introduce tu número de teléfono: ')
		if not telefono.isdigit() or len(telefono) != 9: raise ValueError('El teléfono debe tener 9 dígitos.')
		email_personal = input('Introduce tu correo electrónico personal: ')
		if not email_personal.endswith('@gmail.com'): raise ValueError('Debe introducir un correo válido.')

		if sheet_name == 'Alumnos':
			grupo_actual = input('Introduce tu curso (DAW1 o DAW2): ')
			if grupo_actual != 'DAW1' and grupo_actual != 'DAW2': raise ValueError('Debe introducir un grupo válido.')

		if sheet_name == 'Conserjeria' or sheet_name == 'Limpieza':
			turno = input('Introduce tu turno (Mañana o Tarde): ')
			if turno != 'Mañana' and turno != 'Tarde': raise ValueError('Debe introducir un turno válido.')

		if sheet_name == 'Limpieza':
			zona_asignada = input('Introduce la planta de tu zona asignada (Planta Baja, Planta 1 o Planta 2): ')
			if zona_asignada != 'Planta Baja' and zona_asignada != 'Planta 1' and zona_asignada !='Planta 2': raise ValueError('Debe introducir una zona válida.')

		match sheet_name:
			case 'Alumnos':
				personal = create_alumno(nombre, apellidos, telefono, email_personal, grupo_actual, data)
			case 'Profesores':
				personal = create_profesor(nombre, apellidos, telefono, email_personal, data)
			case 'Conserjeria':
				personal = create_conserje(nombre, apellidos, telefono, email_personal, turno, data)
			case 'Limpieza':
				personal = create_limpieza(nombre, apellidos, telefono, email_personal, turno, zona_asignada, data)
			case _:
				print('Personal inválido')

		print('Creado correctamente!\n\n')
	except ValueError as e:
		print(f'{e}\n\n')

	return personal

def baja_personal_view(data:dict, sheet_name:str):
	personal = None
	try:
		id = input('Introduce tu id: ')
		if not id: raise ValueError('Debe introducir un id válido.')

		personal = baja_personal(id, data, sheet_name)

		print('Personal dado de baja correctamente.\n\n')
	except ValueError as e:
		print(e)

	return personal

def cambiar_turno_view(data:dict):
	personal = None
	try:
		id = input('Introduce tu id: ')
		if not id: raise ValueError('Debe introducir un id válido.')

		turno = input('Introduce tu turno (Mañana o Tarde): ')
		if turno != 'Mañana' and turno != 'Tarde': raise ValueError('Debe introducir un turno válido.')

		personal = cambiar_turno(id, turno, data)

		print('Turno cambiado correctamente.\n\n')
	except ValueError as e:
		print(e)

	return personal

def cambiar_zona_view(data:dict):
	personal = None
	try:
		id = input('Introduce tu id: ')
		if not id: raise ValueError('Debe introducir un id válido.')

		zona_asignada = input('Introduce la planta de tu zona asignada (Planta Baja, Planta 1 o Planta 2): ')
		if zona_asignada != 'Planta Baja' and zona_asignada != 'Planta 1' and zona_asignada !='Planta 2': raise ValueError('Debe introducir una zona válida.')

		personal = cambiar_zona(id, zona_asignada, data)

		print('Zona cambiada correctamente.\n\n')
	except ValueError as e:
		print(e)

	return personal

def asignar_asignatura_profesor_view(data:dict):
	try:
		id_profesor = input('Introduce tu id: ')
		if not id_profesor: raise ValueError('Debe introducir un id válido.')

		id_asignatura = input('Introduce el id de la asignatura: ')
		if not id_asignatura: raise ValueError('Debe introducir un id válido.')

		asignar_asignatura_profesor(id_profesor, id_asignatura, data)

		print('Asignatura asignada correctamente.\n\n')
	except ValueError as e:
		print(e)

def intro_mod_nota_view(data:dict):
	try:
		grupo_actual = input('Introduce tu curso (DAW1 o DAW2): ')
		if grupo_actual != 'DAW1' and grupo_actual != 'DAW2': raise ValueError('Debe introducir un grupo válido.')

		print('\n===Alumnos===')
		for alumn in queries.get_alumnos(data):
			print(f'- {alumn.get('id_persona')}: {alumn.get('nombre')} {alumn.get('apellidos')}')
		id_alumno = input('Introduce el id de un alumno: ')
		if not id_alumno: raise ValueError('Debe introducir un id válido.')

		print('\n===Asignaturas===')
		for asignatura in queries.get_asignaturas(data):
			print(f'- {asignatura.get('id_asignatura')}: {asignatura.get('nombre')}')
		id_asignatura = input('Introduce el id de la asignatura: ')
		if not id_asignatura: raise ValueError('Debe introducir un id válido.')

		convocatoria = input('Introduce una convocatoria (Trimestre 1, Trimestre 2, Evaluación Final 1 o Evaluación Final 2): ')
		if convocatoria != 'Trimestre 1' and convocatoria != 'Trimestre 2' and convocatoria != 'Evaluación Final 1' and convocatoria != 'Evaluación Final 2':
			raise ValueError('Debe introducir un grupo válido.')

		# asignar_asignatura_profesor(id_profesor, id_asignatura, data)

		print('Asignatura asignada correctamente.\n\n')
	except ValueError as e:
		print(e)

def comprobar_alertas(data:dict):
	alerts = []

	# ALUMNOS
	alumnos = list(filter(lambda a: not a.get('fecha_salida') or pd.isna(a.get('fecha_salida')), queries.get_alumnos(data)))
	grupos = ('DAW1', 'DAW2')
	MIN = 10
	MAX = 20

	for grupo in grupos:
		alumnos_grupo = len(list(filter(lambda a: a.get('grupo_actual') == grupo, alumnos)))

		if alumnos_grupo < MIN: alerts.append(f'Faltan alumnos en {grupo} (Actual: {alumnos_grupo} / Mínimo: 10).')
		elif alumnos_grupo > MAX: alerts.append(f'Sobran alumnos en {grupo} (Actual: {alumnos_grupo} / Máximo: 20).')

	# PROFESORES
	asignaturas = queries.get_asignaturas(data)

	asignaturas_sin_profesor = list(filter(lambda a: not a.get('id_profesor_asignado'), asignaturas))

	if asignaturas_sin_profesor:
		for asignatura in asignaturas_sin_profesor:
			alerts.append(f'La asignatura {asignatura.get("nombre")} no tiene profesor asignado.')

	# CONSERJERIA
	conserjeria = list(filter(lambda c: not c.get('fecha_salida') or pd.isna(c.get('fecha_salida')), queries.get_conserjeria(data)))
	if len(conserjeria) < 4: alerts.append('Falta personal de conserjería')

	conserjeria_manana = len(list(filter(lambda c: c.get('turno') == 'Mañana', conserjeria)))
	conserjeria_tarde = len(list(filter(lambda c: c.get('turno') == 'Tarde', conserjeria)))
	if conserjeria_manana != 2 or conserjeria_tarde != 2: alerts.append('Reparto de turnos de conserjería incorrecto')

	#LIMPIEZA
	limpieza = list(filter(lambda l: not l.get('fecha_salida') or pd.isna(l.get('fecha_salida')), queries.get_limpieza(data)))
	if len(limpieza) < 6: alerts.append('Falta personal de limpieza')

	limpieza_manana = len(list(filter(lambda l: l.get('turno') == 'Mañana', limpieza)))
	limpieza_tarde = len(list(filter(lambda l: l.get('turno') == 'Tarde', limpieza)))
	if len(limpieza) == 6 and (limpieza_manana != 3 or limpieza_tarde != 3): alerts.append('Reparto de turnos del personal de limpieza incorrecto')

	zonas_limpieza = (
		('Planta Baja', 'Mañana'),
		('Planta Baja', 'Tarde'),
		('Planta 1', 'Mañana'),
		('Planta 1', 'Tarde'),
		('Planta 2', 'Mañana'),
		('Planta 2', 'Tarde')
	)

	for planta, turno in zonas_limpieza:
		if not any(l.get('zona_asignada') == planta and l.get('turno') == turno for l in limpieza):
			alerts.append('Zonas asignadas al personal limpieza mal repartidos')
			break

	if alerts:
		print('\n[!] ALERTAS Y ESTADO DEL CENTRO:')

		for alerta in alerts:
			print(f'\t[!] ALERTA: {alerta}')

		print('====================================================================')

def main():
	data = queries.get_data(FILE_PATH)

	while True:
		alerts = []

		print("====================================================================")
		print("SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW")
		print("====================================================================")

		comprobar_alertas(data)
		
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
					create_personal_view(data, 'Alumnos')
				case 2:
					create_personal_view(data, 'Profesores')
				case 3:
					create_personal_view(data, 'Conserjeria')
				case 4:
					create_personal_view(data, 'Limpieza')
				case 5:
					baja_personal_view(data, 'Alumnos')
				case 6:
					baja_personal_view(data, 'Profesores')
				case 7:
					baja_personal_view(data, 'Conserjeria')
				case 8:
					baja_personal_view(data, 'Limpieza')
				case 9:
					cambiar_turno_view(data)
				case 10:
					cambiar_zona_view(data)
				case 11:
					asignar_asignatura_profesor_view(data)
				case 12:
					intro_mod_nota_view(data)
				case 13:
					pass
				case 14:
					pass
				case 15:
					queries.guardar_cambios(data, FILE_PATH)
					print('Hasta luego!!')
					break
				case _:
					print("Opción no válida.")
		except Exception as e:
			print(e)
if __name__ == '__main__':
	main()
