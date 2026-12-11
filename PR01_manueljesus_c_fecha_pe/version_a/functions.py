from datetime import date

def create_alumno(nombre:str, apellidos:str, telefono:str, email_personal:str, grupo_actual:str, data:dict) -> dict:
	id_persona = f'ALU{grupo_actual[len(grupo_actual) - 1]}{len(filter(lambda a: a.get('grupo_actual') == grupo_actual, data.get('Alumnos'))):02d}'
	email_corporativo = f'al{grupo_actual[len(grupo_actual) - 1]}{len(filter(lambda a: a.get('grupo_actual') == grupo_actual, data.get('Alumnos'))):02d}@g.educaand.es'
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
		"fecha_salida": "",
		"grupo_actual": grupo_actual,
		"curso_academico": curso_academico,
	}

	# TODO: crear y llamar a una función que modifique el excell añadiendo el alumno

	return alumn

def create_profesor(nombre:str, apellidos:str, telefono:str, email_personal:str, grupo_actual:str, data:dict) -> dict:
	id_persona = f'ALU{grupo_actual[len(grupo_actual) - 1]}{len(filter(lambda a: a.get('grupo_actual') == grupo_actual, data.get('Alumnos'))):02d}'
	email_corporativo = f'al{grupo_actual[len(grupo_actual) - 1]}{len(filter(lambda a: a.get('grupo_actual') == grupo_actual, data.get('Alumnos'))):02d}@g.educaand.es'
	fecha_ingreso = date.today()
	curso_academico = f'{date.today().year}-{date.today().year + 1}'

	profesor ={
		"id_persona": id_persona,
		"nombre": nombre,
		"apellidos": apellidos,
		"telefono": telefono,
		"email_corporativo": email_corporativo,
		"email_personal": email_personal,
		"fecha_ingreso": fecha_ingreso,
		"fecha_salida": "",
		"grupo_actual": grupo_actual,
		"curso_academico": curso_academico,
	}

	# TODO: crear y llamar a una función que modifique el excell añadiendo el profesor

	return profesor

def create_conserje(nombre:str, apellidos:str, telefono:str, email_personal:str, turno:str, data:dict) -> dict:
	# TODO: crear y llamar a una función que modifique el excell añadiendo el conserje
	pass

def create_limpieza(nombre:str, apellidos:str, telefono:str, email_personal:str, grupo_actual:str, data:dict) -> dict:
	# TODO: crear y llamar a una función que modifique el excell añadiendo el personal de limpieza
	pass
