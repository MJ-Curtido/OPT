import pandas as pd

def get_data(file_path):
	data = {}
	
	with pd.ExcelFile(file_path) as xls:
		for sheet in xls.sheet_names:
			df = pd.read_excel(xls, sheet_name=sheet)
			df = df.fillna("")

			data[sheet] = df.to_dict(orient="records")

	return data

def guardar_cambios(data: dict, file_path: str):
    with pd.ExcelWriter(file_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as file:
        for sheet_name, registros in data.items():
            df = pd.DataFrame(registros)
            df.to_excel(file, sheet_name=sheet_name, index=False)
