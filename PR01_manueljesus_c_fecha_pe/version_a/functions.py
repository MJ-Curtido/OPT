from datetime import date
import unicodedata
import pandas as pd
import queries

def normalize(text:str):
	result = unicodedata.normalize('NFD', text.lower())
	result = ''.join(char for char in result if not unicodedata.combining(char))
	return result

def create_alumno(nombre:str, apellidos:str, telefono:str, email_personal:str, grupo_actual:str, data:dict) -> dict:
	SHEET_NAME = 'Alumnos'
	SHEET_NOTAS = 'Notas'

	if any(str(personal.get('telefono')) == str(telefono) for sheet in data.values() for personal in sheet):
		raise ValueError('Teléfono ya registrado.')

	if any(personal.get('email_personal') == email_personal for sheet in data.values() for personal in sheet):
		raise ValueError('Email ya registrado.')
		
	num_grupo = grupo_actual[-1]
	identificador = len(list(filter(lambda a: a.get('grupo_actual') == grupo_actual, data.get(SHEET_NAME)))) + 1
	id_persona = f'ALU{num_grupo}{identificador:02d}'
	email_corporativo = f'al{num_grupo}{identificador:02d}@g.educaand.es'
	fecha_ingreso = date.today()
	curso_academico = f'{date.today().year}-{date.today().year + 1}'

	alumn ={
		"id_persona": id_persona,
		"nombre": nombre,
		"apellidos": apellidos,
		"telefono": telefono,
		"email_corporativo": email_corporativo,
		"email_personal": email_personal,
		"fecha_ingreso": fecha_ingreso,
		"fecha_salida": None,
		"grupo_actual": grupo_actual,
		"curso_academico": curso_academico,
	}

	data[SHEET_NAME].append(alumn)

	asignaturas = list(filter(lambda a: a.get('grupo') == grupo_actual, queries.get_asignaturas(data)))
	matriculas = []

	for a in asignaturas:
		matriculas.append({
			"curso_academico": curso_academico,
			"id_alumno": id_persona,
			"grupo": grupo_actual,
			"id_asignatura": a.get('id_asignatura'),
			"trimestre_1": None,
			"trimestre_2": None,
			"evaluacion_final_1": None,
			"evaluacion_final_2": None
		})

	data[SHEET_NOTAS].extend(matriculas)

	return alumn

def create_profesor(nombre:str, apellidos:str, telefono:str, email_personal:str, data:dict) -> dict:
	SHEET_NAME = 'Profesores'
	
	if any(str(personal.get('telefono')) == str(telefono) for sheet in data.values() for personal in sheet):
		raise ValueError('Teléfono ya registrado.')
	
	if any(personal.get('email_personal') == email_personal for sheet in data.values() for personal in sheet):
		raise ValueError('Email ya registrado.')
	
	identificador = len(data.get(SHEET_NAME)) + 1
	id_persona = f'PROF1{identificador:02d}'
	email_corporativo = f'{normalize(nombre[0])}{normalize(apellidos.split()[0])}@g.educaand.es'
	fecha_ingreso = date.today()
	curso_academico = f'{date.today().year}-{date.today().year + 1}'
	
	professor ={
		"id_persona": id_persona,
		"nombre": nombre,
		"apellidos": apellidos,
		"telefono": telefono,
		"email_corporativo": email_corporativo,
		"email_personal": email_personal,
		"fecha_ingreso": fecha_ingreso,
		"fecha_salida": None,
		"curso_academico": curso_academico,
		"asignaturas_impartidas": None,
	}
	
	data[SHEET_NAME].append(professor)
	
	return professor

def create_conserje(nombre:str, apellidos:str, telefono:str, email_personal:str, turno:str, data:dict) -> dict:
	SHEET_NAME = 'Conserjeria'
	
	if any(str(personal.get('telefono')) == str(telefono) for sheet in data.values() for personal in sheet):
		raise ValueError('Teléfono ya registrado.')
	
	if any(personal.get('email_personal') == email_personal for sheet in data.values() for personal in sheet):
		raise ValueError('Email ya registrado.')
	
	identificador = len(data.get(SHEET_NAME)) + 1
	id_persona = f'CNS{identificador:03d}'
	fecha_ingreso = date.today()
	
	conserje ={
		"id_persona": id_persona,
		"nombre": nombre,
		"apellidos": apellidos,
		"telefono": telefono,
		"email_corporativo": None,
		"email_personal": email_personal,
		"fecha_ingreso": fecha_ingreso,
		"fecha_salida": None,
		"turno": turno,
	}
	
	data[SHEET_NAME].append(conserje)
	
	return conserje

def create_limpieza(nombre:str, apellidos:str, telefono:str, email_personal:str, turno:str, zona_asignada:str, data:dict) -> dict:
	SHEET_NAME = 'Limpieza'
		
	if any(str(personal.get('telefono')) == str(telefono) for sheet in data.values() for personal in sheet):
		raise ValueError('Teléfono ya registrado.')
	
	if any(personal.get('email_personal') == email_personal for sheet in data.values() for personal in sheet):
		raise ValueError('Email ya registrado.')
	
	identificador = len(data.get(SHEET_NAME)) + 1
	id_persona = f'LMP{identificador:03d}'
	fecha_ingreso = date.today()
	
	limpieza ={
		"id_persona": id_persona,
		"nombre": nombre,
		"apellidos": apellidos,
		"telefono": telefono,
		"email_corporativo": None,
		"email_personal": email_personal,
		"fecha_ingreso": fecha_ingreso,
		"fecha_salida": None,
		"turno": turno,
		"zona_asignada": zona_asignada,
	}
	
	data[SHEET_NAME].append(limpieza)
	
	return limpieza

def baja_personal(id:str, data:dict, sheet_name:str):
	personal = next(filter(lambda p: p.get('id_persona') == id, data.get(sheet_name)), None)

	if personal is None:
		raise ValueError('No existe personal con ese identificador.')

	if personal.get('fecha_salida'):
		raise ValueError('Este personal ya está dado de baja.')

	personal['fecha_salida'] = date.today()

	return personal

def cambiar_turno(id:str, turno:str, data:dict):
	personal = next(filter(lambda p: p.get('id_persona') == id, queries.get_conserjeria(data) + queries.get_limpieza(data)), None)
	
	if personal is None:
		raise ValueError('No existe personal con ese identificador.')

	if personal.get('fecha_salida'):
		raise ValueError('Este personal ya está dado de baja.')

	personal['turno'] = turno

	return personal

def cambiar_zona(id:str, zona_asignada:str, data:dict):
	SHEET_NAME = 'Limpieza'
	personal = next(filter(lambda p: p.get('id_persona') == id, data.get(SHEET_NAME, [])), None)
	
	if personal is None:
		raise ValueError('No existe personal con ese identificador.')

	if personal.get('fecha_salida'):
		raise ValueError('Este personal ya está dado de baja.')

	personal['zona_asignada'] = zona_asignada

	return personal

def asignar_asignatura_profesor(id_profesor:str, id_asignatura:str, data:dict):
	MAX_ASIG = 4

	profesor = next(filter(lambda p: p.get('id_persona') == id_profesor, queries.get_profesores(data)), None)
	if profesor is None: raise ValueError('No existe profesor con ese identificador.\n')
	asignaturas_profesor = list(filter(lambda a: a != '' and a is not None, profesor.get('asignaturas_impartidas').split(', ')))
	if profesor.get('asignaturas_impartidas') and len(asignaturas_profesor) >= MAX_ASIG:
		raise ValueError('Ya tienes el máximo número de asignaturas.\n')

	asignatura = next(filter(lambda a: a.get('id_asignatura') == id_asignatura, queries.get_asignaturas(data)), None)
	if asignatura is None: raise ValueError('No existe asignatura con ese identificador.\n')
	if asignatura.get('id_profesor_asignado') and not pd.isna(asignatura.get('id_profesor_asignado')):
		raise ValueError('La asignatura seleccionada ya tiene profesor.\n')
	
	asignaturas_profesor.append(asignatura.get('id_asignatura'))
	profesor['asignaturas_impartidas'] = (', ').join(asignaturas_profesor)
	asignatura['id_profesor_asignado'] = id_profesor
