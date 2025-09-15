from collections import OrderedDict
import pandas as pd
import json

def create_column_hierarchy(data):
    headers = OrderedDict()  # Using OrderedDict to maintain order
    for item in data:
        for key, value in item.items():
            if isinstance(value, dict):
                for subkey in value.keys():
                    headers["{0}@{1}".format(key, subkey)] = None  # Add to dictionary while maintaining order
            else:
                headers[key] = None  # Add to dictionary while maintaining order
    return list(headers.keys())  # Return keys in order

def create_excel(data_file, filename):
    with open(data_file, 'r') as file:
        data = json.load(file)
        
    df = pd.json_normalize(data)
    column_headers = create_column_hierarchy(data)
    df.columns = pd.MultiIndex.from_tuples([(header.split('@')) for header in column_headers])
    df.to_excel("{}.xlsx".format(file_name))

#create_excel("database.json", "hello")
