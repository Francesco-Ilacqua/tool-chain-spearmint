import os
import json

# Funzione per verificare se le sezioni *report* hanno le stesse chiavi del template fornito
def check_report_sections(data):
    report_keys_template = {
        "catapult_report": {
            "power_pro",
            "main"
        },
        "innovus_report": {
            "Gates",
            "TNS",
            "power",
            "Density",
            "Violating Paths",
            "Cells",
            "Area",
            "WNS",
            "All Paths"
        },
        "DC_ext_report": {
            "dc_slack_status",
            "dc_slack_value",
            "power",
            "area"
        }
    }

    for report_key, expected_keys in report_keys_template.items():
        # Verifica se la chiave "report" esiste nel file JSON
        if report_key in data:
            # Confronta le chiavi presenti con quelle attese
            actual_keys = set(data[report_key].keys())
            if actual_keys != expected_keys:
                return False
        else:
            # Se manca una chiave "report" obbligatoria
            return False

    return True

# Funzione per elaborare una directory specifica
def process_directory(directory):
    for filename in os.listdir(directory):
        if filename.startswith("response_") and filename.endswith(".json"):
            file_path = os.path.join(directory, filename)
            try:
                # Apriamo e carichiamo il contenuto del file
                with open(file_path, 'r') as file:
                    data = json.load(file)
                    # Se le sezioni report non sono conformi, cancelliamo il file
                    if not check_report_sections(data):
                        input()
                        os.remove(file_path)
                        print(f"Deleted: {filename} from {directory}")
            except (json.JSONDecodeError, FileNotFoundError, PermissionError) as e:
                print(f"Error processing {filename}: {e}")

# Lista delle directory da controllare
directories = [
    "scripts/tables/response",
    "scripts/tables/sync",
    "scripts/tables/sync_done"
]

# Iteriamo su tutte le directory
for directory in directories:
    print(f"Processing directory: {directory}")
    process_directory(directory)
