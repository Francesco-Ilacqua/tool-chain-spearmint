def remove_duplicates(dictionary_vector, unique_key="index"):
    seen_entries = set()
    unique_entries = []

    for entry in dictionary_vector:
        # Se l'entry ha la chiave "index", la utilizziamo per identificare i duplicati
        if unique_key in entry:
            filtered_entry = {key: value for key, value in entry.items() if key != unique_key}

            # Convertiamo l'entry filtrata in una tupla per verificare i duplicati
            entry_tuple = tuple(filtered_entry.items())

            # Se la tupla non è nel set, è un'entry unica
            if entry_tuple not in seen_entries:
                seen_entries.add(entry_tuple)
                unique_entries.append(entry)
        else:
            # Se l'entry non ha la chiave "index", la aggiungiamo direttamente
            unique_entries.append(entry)

    return unique_entries

# Esempio di utilizzo
vector_of_dicts = [
    {"index": 1, "key1": "value1", "key2": "value2"},
    {"index": 2, "key1": "value1", "key2": "value2"},
    {"index": 1, "key1": "value1", "key2": "value2", "extra_key": "extra_value"},
    {"index": 3, "key1": "value1", "key2": "value2"},
    {"key1": "value1", "key2": "value2"},  # Una riga senza la chiave "index"
]

unique_entries = remove_duplicates(vector_of_dicts, unique_key="index")

# Stampa il risultato
print(unique_entries)

