import pandas as pd

def get_data(file_path):
	data = {}
	
	with pd.ExcelFile(file_path) as xls:
		for sheet in xls.sheet_names:
			df = pd.read_excel(xls, sheet_name=sheet)
			df = df.fillna("")

			data[sheet] = df.to_dict(orient="records")

	return data

def create_personal(personal:dict, file_path:str, sheet_name:str):
	df = pd.read_excel(file_path, sheet_name=sheet_name)
	df.loc[len(df)] = personal

	with pd.ExcelWriter(file_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as file:
		df.to_excel(file, sheet_name=sheet_name, index=False)

def matricular_alumno(matriculas:list[dict], file_path:str):
	SHEET_NAME = 'Notas'
	df = pd.read_excel(file_path, sheet_name=SHEET_NAME)
	new_df = pd.DataFrame(matriculas)
	df = pd.concat([df, new_df], ignore_index=True)

	with pd.ExcelWriter(file_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as file:
		df.to_excel(file, sheet_name=SHEET_NAME, index=False)

def baja_personal(personal:dict, file_path:str, sheet_name:str):
	df = pd.read_excel(file_path, sheet_name=sheet_name)
	df = df.fillna("")

	df.loc[df['id_persona'] == personal['id_persona'],'fecha_salida'] = personal['fecha_salida']

	with pd.ExcelWriter(file_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as file:
		df.to_excel(file, sheet_name=sheet_name, index=False)
