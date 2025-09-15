vector1 = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]
additional_values = ["New York", "San Francisco"]

# Aggiungi una nuova chiave "city" a ciascun dizionario in vector1 utilizzando i valori da additional_values
for i, value in enumerate(additional_values):
    vector1[i]["city"] = value

# Visualizza il vettore risultante
print(vector1)

