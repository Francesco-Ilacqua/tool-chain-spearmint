from itertools import product
import json
import sys

arg1 = sys.argv[1]

global table

table = { "tool_chain": [],"main": [], "catapult": [], "DC_ext": [], "innovus": []}

list_ = []

json_file = "conv2d.json"
#json_file = "../../tables/database.json"

#json_file = "db.json"

def generate_vector(start, end, step):
    return list(range(start, end + 1, step))

def base_tab():

	global table

	table["tool_chain"] = {"status": "catapult_ready", "index": None }

	table["main"] = { 

			"SRC_DIR": "src_conv2d_m4_v10",
			#"CXX_NAME": "conv2d_m4_v10_reconf",
			"CXX_NAME": "conv2d_m4_v10_reconf_reducedbitwidth",
			"FREQ": 300,
			"MUL_LIST": "casu", 
			"INCH": 4, 
			"OUTCH": 4
			}

	table["catapult"] = {

			#"s_cata": "catapult_script_advanced_conv2d_ccore.tcl", 
			"s_cata": "catapult_conv2d_reducedbitwidth_c.tcl", 
			"power_pro": 0,
			"dc_int_rtl": 0, 
			"GOAL": "latency",
			"CatapultFreq": 300,
   
			# loop knobs 
   				# 3.pipeline disabled, 
       			# 2 pipeline init interval 2
				# 1 pipeline init interval 1
				# 0 half unrolling 
				# -1 full unrolling
			
			"lp_init" : 3,
			"lp_ci" : 3,
			"lp_k_h&w" : 1,
			"lp_co" : 2,
			"lp_wb" : -1,
			"lp_q" : 0
			}

	table["DC_ext"] = {

			"s_dce": "concat_dc_base.tcl", 
			#"netlist_DCE": "concat_power_conv2d_m4_v10_reconf.vhdl", 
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
		
def mult():
    global list_
    
    #freq_list = generate_vector(100, 1600, 100)
    freq_list = [ 100 ]
    for freq in freq_list:
        for outch in [ 4 ]:
            tab = {
                "tool_chain": dict(table["tool_chain"]),
                "main": dict(table["main"]),
                "catapult": dict(table["catapult"]),
                "DC_ext": dict(table["DC_ext"]),
                "innovus": dict(table["innovus"])
            }

            tab["main"]["FREQ"] = freq
            tab["catapult"]["CatapultFreq"] = freq
            tab["main"]["OUTCH"] = outch
            tab["innovus"]["F_scale"] = 0.25
            list_.append( dict(tab))
		
def main():
	base_tab()
	mult()
	exp_json( list_ )
	#print(table)
	#print( list_[0]["tool_chain"]["status"] )
 
def main_short():
	base_tab()
	exp_json( [ table ] )
	print(table)



if arg1 == "short":
	main_short()
else :
    main()
    