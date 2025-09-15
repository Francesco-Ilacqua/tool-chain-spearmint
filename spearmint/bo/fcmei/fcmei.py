import math
import numpy as np
import json
import os
import time
import random
import correction as crr
from datetime import datetime
import dbcache as db
import os


Response = []



timeout = 60*60*24*5   #60sec for 60 min for 24h for 5 days
base_dict = "/home/ilacqua/spearmint/examples/fcmei/fcmei.json"
req_location = "/home/ilacqua/tool_chain/request/"
resp_location = "/home/ilacqua/tool_chain/response/"
flag_location = "/home/ilacqua/tool_chain/flags/"
flag_full_path = "/home/ilacqua/tool_chain/flags/fc_done.flag"

db_bck = "/home/ilacqua/tool_chain/results/"

# if set true disables the generation of request and reads the response from the example
debug = False
#debug = True

#os.makedirs(flag_location, exist_ok=True)
#os.makedirs(db_bck, exist_ok=True)


infinit = 1e10

#inch_list = [ 4 ]

def set_flag():
    def create_empty_file_if_not_exists(file_name):
        if not os.path.exists(file_name):
            with open(file_name, 'w') as file:
                pass  # The file is created, but nothing is written to it.
        else:
            #print("File already exists and will not be overwritten.")
            pass
    create_empty_file_if_not_exists( flag_full_path )

def read_json(file_path):
    json_data = []
    with open(file_path, 'r') as json_file:
        json_data = json.load(json_file)
    return json_data
  
def save_json(json_data, file_name):
    # performs the save operation of the json
    if debug :
        print("debug, save req skipped")
        return
    with open(file_name, 'w') as json_file:
        json.dump(json_data, json_file)
   
def wait_and_read_json(file_path, timeout_):
    
    if debug:
        print("debug, read req skipped")
        time.sleep(5)
        debug_response = read_json(base_dict)
        return debug_response
    start_time = time.time()
    while not os.path.exists(file_path):
        if time.time() - start_time > timeout_:
            return -1
        time.sleep(1)  # Wait for 1 second before checking again

    with open(file_path, 'r') as f:
        json_data = json.load(f)
    return json_data

def evaluate(job_id, params, iteration):
    global Response
    
    job_id_ = job_id
    Response = {}
    print "generating new query"
    # unpacking
    print params
    # generating from input vector
    Freq = int(params['FREQ']) * 200 
    Outch = int(params['OUTCH']) * 4
    
    # Outch = outch_list[int(params['OUTCH'])]
    Inch = 1024
 
    # packing
    print base_dict
    print "ok"
    Request = read_json(base_dict)
    print Request
    print "ciao"
    
    Request["main"]["FREQ"] = Freq
    Request["catapult"]["CatapultFreq"] = Freq
    Request["main"]["INCH"] = Inch
    Request["main"]["OUTCH"] = Outch
    
    def adj( value ):
        if value >= 2:
            return value+1
        else:
            return value
        
    def adj_k( value ):
        data = [ 0, 1, 4 ]
        return data[value]
    
    print "ok3"
    
    Request["catapult"]["lp_init"] = adj(int(params['lp_init']))
    Request["catapult"]["lp_c"] = int(params['lp_c'])
    Request["catapult"]["lp_k"] = adj_k(int(params['lp_k']))
    Request["catapult"]["lp_wb"] = adj(int(params['lp_wb']))
    Request["catapult"]["lp_q"] = adj(int(params['lp_q']))
    Request["tool_chain"]["status"] = "catapult_ready"
    Request["tool_chain"]["spearmint_id"] = job_id_
    Request["tool_chain"]["spearmint_id_number"] = iteration
    
    #Request["tool_chain"]["job_id"] = 0
    print "final request"
    print Request
    # saving json
    
    #Request["tool_chain"]["job_id"] = job_id
    save_json(Request, "{0}Req_{1}.json".format(req_location, job_id_))
    print "evaluating {0}".format(params)
    Response = wait_and_read_json("{0}response_Req_{1}.json".format(resp_location, job_id_), timeout)
    
    err_code=1
    status = Response["tool_chain"]["status"]
    
    print "----"
    print Response
    print "----"
    
    if 'error' in status:
        print("error_tool_chain")
        err_code=-1
        return {
            "Area": infinit,
            "Power": infinit,
            "Latency": infinit,
            "error": err_code
            }
        
    print( "--AREA: ", Response["innovus_report"]["Area"] )
    area = crr.area_correction_sram( Outch, Response["innovus_report"]["Area"] * ( 10**-6) )
    print( "adj area [mm^2] : ", area )
    
    print( "--power: ", Response["innovus_report"]["power"]["total"] )
    power = Response["innovus_report"]["power"]["total"]
    print( "adj power [mw]: ", power )
    
    lat0= int (Response["catapult_report"]["main"]["latency"]["en_quant_tb_0"] )
    lat1= int (Response["catapult_report"]["main"]["latency"]["en_quant_tb_1"] )
    print("lat0, lat1 : ", lat0, lat1 )
    latency = crr.latency_correction( Inch, Outch, lat0, lat1)
    print("adj latency [in ns]: ", latency )
    
    print "ok4"
    # generating results
    #results_ = params
    results_={}
    print "ok5"
    
    results_["iteration"]=iteration
    print "ok6"
    results_["resp_dict"]=Response
    print "ok7"
    results_["Area"] = area
    results_["Power"] = power
    results_["Latency"] = latency
    results_["error"] = err_code
    print "ok8"
    json_location_ = "{}/{}.json".format(db_bck, job_id_)
    save_json( results_, json_location_ )
    
    set_flag()
    
    return {
        "Area": area,
        "Power": power,
        "Latency": latency,
        "error": err_code
    }

def main(job_id, params):
    print( "\n----job_id----\n",job_id,"\n---params---\n", params, "\n")
    if job_id == 1:
        working_directory = os.getcwd()
        current_time = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
        data = {
            "working_directory": working_directory,
            "start_time": current_time
            }
        save_json( data, "data.json")
        start_time = current_time
    else :
        ttt = 0.3 * int( job_id )
        if job_id > 10 :
            ttt = 1
        time.sleep( ttt )
        env_data = read_json( "data.json" )
        start_time = env_data["start_time"]
        
    try:
        job_id_name = "fc_{0}x{1}".format(start_time, job_id)
        evaluated_ = evaluate(job_id_name, params, job_id)
        return evaluated_
    except Exception as ex:
        print ex
        print 'An error occurred'
        #return np.nan

def test():
    job_id_ = "Req_test_fc"
    params_ = { "FREQ" : 1, 
                "OUTCH" : 1, 
                "lp_init" : 3,
                "lp_ci" : 4, 
                "lp_k" : 2,
                "lp_wb" :3, 
                "lp_q" : 3 }

    try:
        return evaluate(job_id_, params_)
    except Exception as ex:
        print ex
        print 'An error occurred'
        #return np.nan
    
if __name__ == '__main__':
    #pass
    test()
