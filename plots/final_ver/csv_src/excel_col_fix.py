from openpyxl import load_workbook

def adjust(excel_path):
    wb = load_workbook(excel_path)
    ws = wb.active

    for col in ws.columns:
        max_length = 0
        column = col[0].column_letter  # Prendi la lettera della colonna
        for cell in col:
            try:
                if cell.value is not None:  # Controlla che il valore non sia None
                    cell_length = len(str(cell.value))  # Convertilo in stringa
                    if cell_length > max_length:
                        max_length = cell_length
            except Exception as e:  # Cattura qualsiasi altra eccezione
                print(f"Eccezione durante il calcolo della lunghezza: {e}")

        adjusted_width = max_length + 2  # Aggiungi un po' di spazio extra
        ws.column_dimensions[column].width = adjusted_width

    wb.save(excel_path)