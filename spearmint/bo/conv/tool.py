import math
import numpy as np
import json
import os
import time

timeout = 6*60*60
base_dict = "/home/ilacqua/spearmint/examples/tool_chain/conv2d.json"
req_location = "/home/ilacqua/tool_chain/Request/"
resp_location = "/home/ilacqua/tool_chain/response/"


def read_json(file_path):
	json_data = []
	with open(file_path, 'r') as json_file:
		json_data = json.load(json_file)
	return json_data
  
def save_json( json_data, file_name = "" ):
	#performs the save operation of the json
	with open( file_name, 'w') as json_file:
		json.dump(json_data, json_file)
  
def wait_and_read_json(file_path, timeout_):
	start_time = time.time()
	while not os.path.exists(file_path):
		if time.time() - start_time > timeout_:
			#raise TimeoutError(f"Timeout waiting for file at {file_path}")
			raise TimeoutError
		time.sleep(1)  # Wait for 1 second before checking again

	with open(file_path, 'r') as f:
		json_data = json.load(f)
	return json_data

def evaluate(job_id, params):
	print( "generating new query" )
	#unpacking
	Freq = params['FREQ']
	Inch = params['INCH']
	Outch = params['OUTCH']
	#packing
	Request = read_json( base_dict )
	Request["main"]["FREQ"] = Freq
	Request["catapult"]["CatapultFreq"] = Freq
	Request["main"]["INCH"] = Inch
	Request["main"]["OUTCH"] = Outch
	#saving json
	save_json( Request, f"{req_location}Req_{job_id}.json" )
	print(f"evaluating {params}\n\n")
	try:
		Response = wait_and_read_json( f"{resp_location}response_Req_{job_id}.json", timeout )
	except TimeoutError as e:
		print("Error:", e)
		return np.nan
	
	area = Response["innovus_report"]["Area"]
	return {
		"Area" : area
	}

def main(job_id, params):
	try:
		return evaluate(job_id, params)
	except Exception as ex:
		print ex
		print 'An error occurred'
		return np.nan
	