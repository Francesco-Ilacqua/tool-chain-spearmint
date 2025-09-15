import json
import requests
import pandas as pd
import os

def download_data(acc_name, save_path_json, save_path_csv):
    def download_file_from_server(url, save_path, data=None):
        try:
            response = requests.post(url, json=data, stream=True)
            if response.status_code == 200:
                with open(save_path, 'wb') as file:
                    for chunk in response.iter_content(chunk_size=8192):
                        file.write(chunk)
                print(f"File downloaded in: {save_path}")
            else:
                print(f"Errore in file downloading: {response.status_code}")
                print(response.json()) 
        except Exception as e:
            print(f"Error in DD: {e}")

    try:
        
        url = 'http://gandalf.polito.it:8001/get_all_data'
        json_data_to_send={ 
                            "acc_name" : acc_name,
                            "force": True
                            }
        
        download_file_from_server(url, save_path_json, data=json_data_to_send)
        #acc_name="fc"
        with open(save_path_json, 'r') as f:
            json_data = json.load(f)
        os.remove(save_path_json)
        df = pd.json_normalize(json_data)
        df.to_csv(save_path_csv, index=False)
        print(f"downloaded successfully : {save_path_csv}")
    except Exception as e:
        print(f"catched expection during download : {e}")