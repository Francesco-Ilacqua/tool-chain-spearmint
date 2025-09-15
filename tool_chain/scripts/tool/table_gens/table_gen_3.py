import json
import subprocess
import shutil
import os
import sys

if len(sys.argv) == 1:
    attribute = "main" 
else :
    attribute = sys.argv[1]

#global acc_list = [ "conv2d", "dwconv", "fcmei" ]
global acc_list 
#acc_list = [ "conv2d", "dwconv", "fcmei" ]
acc_list = [ "conv2d" ]
#acc_list = [ "dwconv"]
#acc_list = [ "fcmei"]

short = 1

def run( acc_name, attribute ):
    path = "table_gen_" + acc_name +".py"
    subprocess.run(["python", path] + attribute )
    print(f"runned : {acc_name}")
    
def run_all( attribute ):
    for element in acc_list:
        run(element)
    print(f"runned : {acc_list}")

def merge():

    for i in range(len(acc_list)):
        acc_list[i]+= ".json"
    files_to_merge = acc_list
    merged_data = []

    for file_name in files_to_merge:
        with open(file_name, 'r') as file:
            data = json.load(file)
            merged_data.extend(data)

    output_file = 'merged.json'
    with open(output_file, 'w') as file:
        json.dump(merged_data, file)
    print(f"meged  : {acc_list}")

def inject():
    source_database = 'merged.json'
    destination_database = '../../tables/database.json'
    shutil.copy(source_database, destination_database)
    print("injection database done")
    
def clean():
    directory = os.path.dirname(os.path.abspath(__file__))
    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            file_path = os.path.join(directory, filename)
            os.remove(file_path)
            #print(f"Deleted file: {file_path}")
    print("cleaned")

def main( attribute ):
    run_all( attribute )
    merge()
    inject()
    clean()
    
main( attribute )
