import pandas as pd

def get_data(file_path):
	data = {}
	
	with pd.ExcelFile(file_path) as xls:
		for sheet in xls.sheet_names:
			df = pd.read_excel(xls, sheet_name=sheet)
			df = df.fillna("")

			data[sheet] = df.to_dict(orient="records") # Diccionario con array de dicciona

	return data
