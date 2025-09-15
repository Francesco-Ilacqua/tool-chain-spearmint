from itertools import product
import json
import sys

arg1 = sys.argv[1]

global table

table = { "tool_chain": [],"main": [], "catapult": [], "DC_ext": [], "innovus": []}

list_ = []

json_file = "fcmei.json"
#json_file = "db.json"

def generate_vector(start, end, step):
    return list(range(start, end + 1, step))

def base_tab():

	global table

	table["tool_chain"] = {"status": "catapult_ready", "index": None }

	table["main"] = { 

			"SRC_DIR": "src_fcmei_v3",
			#"CXX_NAME": "conv2d_m4_v10_reconf",
			"CXX_NAME": "fcmei_v3_reconf_reducedbitwidth",
			"FREQ": 100,
			"MUL_LIST": "casu", 
			"INCH": 1024, 
			"OUTCH": 4,
			}

	table["catapult"] = {

			#"s_cata": "catapult_script_advanced_conv2d_ccore.tcl", 
			"s_cata": "catapult_fcmei_reducedbitwidth.tcl", 
			"power_pro": 0,
			"dc_int_rtl": 0, 
			"GOAL": "latency",
			"CatapultFreq": 100,
			"lp_init": 4,
   			"lp_c": 4,
			"lp_k": 4,
			"lp_wb": 4,
			"lp_q": 4
			}

	table["DC_ext"] = {

			"s_dce": "concat_dc_base.tcl", 
			"netlist_DCE": "concat_power_conv2d_m4_v10_reconf.vhdl", 
			"netlist_DCE": "rtl.vhdl",
			"saif_en": 0, 
			"esw_dce": 0.2
			}

	table["innovus"] = {

			"s_inn": "dce", 
			"inn_src": "DC_ext", 
			"netlist_inn": "gate.dc.vhdl", 
			"F_scale": 0.25, 
			"esw_inn": 0.2
			}
			
def exp_json( var ):
	with open( json_file, 'w') as file:
		json.dump( var, file )
  
def exp_json_adv( var, json_path ):
	with open( json_path, 'w') as file:
		json.dump( var, file )
		
def mult():
    global list_
    
    #freq_list = generate_vector(100, 1600, 100)
    freq_list = [100] #[ 100, 500, 1000 ]
    for freq in freq_list:
        for outch in [8]: #[ 8, 16, 32 ]:
            tab = {
                "tool_chain": dict(table["tool_chain"]),
                "main": dict(table["main"]),
                "catapult": dict(table["catapult"]),
                "DC_ext": dict(table["DC_ext"]),
                "innovus": dict(table["innovus"])
            }

            tab["main"]["FREQ"] = freq
            tab["main"]["OUTCH"] = outch
            tab["innovus"]["F_scale"] = 0.25
            tab = {k: tab[k] for k in table}
            list_.append( dict(tab))
def main():
	base_tab()
	mult()
	exp_json( list_ )
	#exp_json( [ table ] )
	#print(table)
	#print( list_[0]["tool_chain"]["status"] )
 
def main_short():
	base_tab()
	exp_json( [ table ] )

def main_test():
	base_tab()
	for i in [ 4, 8, 12 ]:
		table["main"]["OUTCH"] = i
		exp_json_adv( table, f"Req_fcmai_test_{i}.json")
	

if arg1 == "short":
	main_short()
elif arg1 == "test":
    main_test()
else :
    main()
    