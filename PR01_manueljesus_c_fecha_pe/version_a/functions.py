from datetime import date
import queries
import unicodedata

def normalize(text:str):
	result = unicodedata.normalize('NFD', text.lower())
	result = ''.join(char for char in result if not unicodedata.combining(char))
	return result

def create_alumno(nombre:str, apellidos:str, telefono:str, email_personal:str, grupo_actual:str, data:dict, file_path:str) -> dict:
	SHEET_NAME = 'Alumnos'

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

	queries.create_personal(alumn, file_path, SHEET_NAME)

	asignaturas = list(filter(lambda a: a.get('grupo') == grupo_actual, data.get('Asignaturas')))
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

	queries.matricular_alumno(matriculas, file_path)

	return alumn

def create_profesor(nombre:str, apellidos:str, telefono:str, email_personal:str, data:dict, file_path:str) -> dict:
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
	
	queries.create_personal(professor, file_path, SHEET_NAME)
	
	return professor

def create_conserje(nombre:str, apellidos:str, telefono:str, email_personal:str, turno:str, data:dict, file_path:str) -> dict:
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
	
	queries.create_personal(conserje, file_path, SHEET_NAME)
	
	return conserje

def create_limpieza(nombre:str, apellidos:str, telefono:str, email_personal:str, turno:str, zona_asignada:str, data:dict, file_path:str) -> dict:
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
	
	queries.create_personal(limpieza, file_path, SHEET_NAME)
	
	return limpieza

def baja_personal(id:str, data:dict, file_path:str, sheet_name:str):
	personal = next(filter(lambda p: p.get('id_persona') == id, data.get(sheet_name)), None)

	if personal is None:
		raise ValueError('No existe personal con ese identificador.')

	if personal.get('fecha_salida'):
		raise ValueError('Este personal ya está dado de baja.')

	personal['fecha_salida'] = date.today()

	queries.baja_personal(personal, file_path, sheet_name)

	return personal
