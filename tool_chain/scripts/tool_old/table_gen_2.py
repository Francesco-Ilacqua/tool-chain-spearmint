from itertools import product
import json

table = { "tool_chain": [],"main": [], "catapult": [], "DC_ext": [], "innovus": []}
table_flat = {}

table_combo = []
table_combo_flat = []

json_file = "../tables/database.json"

def generate_vector(start, end, step):
    return list(range(start, end + 1, step))

def tool_chain():
    
    global table

    status = ["new"]

    index = [""]

    step_time = [""]

    table["tool_chain"] = {"status": status, "index": index, "step_time": step_time }


def main_variables():

    global table

    main_variables_names = ['SRC_DIR', 'CXX_NAME', 'FREQ', 'MUL_LIST', 'INCH', 'OUTCH']

    SRC_DIR = ["src_conv2d_m4_v10"]
    
    CXX_NAME = ["conv2d_m4_v10_reconf"]

    FREQ = [ 100, 250, 500, 750, 1000 ]
    #generate_vector(100, 1000, 50)

    MUL_LIST = ['gautschi']

    INCH = [4, 32]
    OUTCH = [4, 32]

    table["main"] = { "SRC_DIR": SRC_DIR, "CXX_NAME": CXX_NAME, "FREQ": FREQ, "MUL_LIST": MUL_LIST, "INCH": INCH, "OUTCH": OUTCH}

def catapult_variables():

    global table

    s_cata = ["catapult_script_advanced_conv2d_ccore.tcl"]

    power_pro = [1]

    dc_int_rtl = [1]

    GOAL = ["latency"]

    table["catapult"] = {"s_cata": s_cata, "power_pro": power_pro, "dc_int_rtl": dc_int_rtl, "GOAL": GOAL}

def design_compiler_ext_variables():

    s_dce = ["concat_dc_base.tcl"]

    netlist_DCE = ["rtl.vhdl"]

    saif_en = [1]

    table["DC_ext"] = {"s_dce": s_dce, "netlist_DCE": netlist_DCE, "saif_en": saif_en}

def innovus_variables():

    s_inn = ["layout.tcl"]

    netlist_INN = ["rtl.vhdl"]

    F_scale = [0.5]

    table["innovus"] = {"s_inn": s_inn, "netlist_INN": netlist_INN, "F_scale": F_scale}

def do_all():
    tool_chain()
    main_variables()
    catapult_variables()
    design_compiler_ext_variables()
    innovus_variables()

def flatten_dictionary(d, parent_key='', sep='__'):
    items = []
    for k, v in d.items():
        new_key = "{}__{}".format(parent_key, k) if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dictionary(v, new_key, sep='').items())
        else:
            items.append((new_key, v))
    return dict(items)

def unflatten_dictionary(d, sep='__'):
    result = {}
    for key, value in d.items():
        keys = key.split(sep)
        current_dict = result
        for k in keys[:-1]:
            current_dict = current_dict.setdefault(k, {})
        current_dict[keys[-1]] = value

    return result
	
def main():
    global table_flat
    global table_combo_flat
    global table_combo
    do_all()
    table_flat = flatten_dictionary(table)
    combinations = list(product(*table_flat.values()))
    for combination in combinations:
        result_dict = dict(zip(table_flat.keys(), combination))
        table_combo_flat.append(result_dict)
        
    #flattering + saving results
    for element in table_combo_flat:    
        table_combo.append(unflatten_dictionary( element, sep="__" ))
    with open( json_file, "w") as file:
        json.dump(table_combo, file, separators=(",", ":"))
    
    with open(json_file, 'r') as input_file, open( json_file+"_", 'w') as output_file:
        for line in input_file:
            modified_line = line.replace('},', '},\n')
            modified_line = modified_line.replace('}},', '}},\n')
            output_file.write(modified_line)        
main()    

