import re
import os

global catapult_report 
global DC_ext_report 

def read_report(file_path):
    with open(file_path, 'r') as file:
        report = file.read()
    return report

def extract_slack(report):
    slack_match = re.search(r"Slack:\s+([-+]?\d*\.\d+|\d+)", report)
    if slack_match:
        return float(slack_match.group(1))
    else:
        return None

def extract_area(report):
    area_match = re.search(r"Total Area Score:\s+\S+\s+\S+\s+(\S+)", report)
    if area_match:
        return float(area_match.group(1))
    else:
        return None

def extract_latency_throughput(report):
    design_total_match = re.search(r"Design Total:\s+(\d+)\s+(\d+)\s+(\d+)", report)
    if design_total_match:
        latency = int(design_total_match.group(2))
        throughput = int(design_total_match.group(3))
        return latency, throughput
    else:
        return None, None

def rtl_rpt_report(path):

	global catapult_report
	file_path = path+"/"+'rtl.rpt'
	catapult_report["main"] = {}
	report = read_report(file_path)
	catapult_report["main"]["slack"] = extract_slack(report)
	catapult_report["main"]["area"] = extract_area(report)
	catapult_report["main"]["latency"], catapult_report["main"]["throughput"] = extract_latency_throughput(report)
	#print("Slack: {}".format(slack))
	#print("Area: {}".format(area))
	#print("Latency: {}".format(latency))
	#print("Throughput: {}".format(throughput))

def power_rpt_report(path):
	
	global catapult_report
	file_path = path+"/"+'power.rpt'
	# Open the file in read mode
	with open(file_path, 'r') as file:
		# Initialize an empty list to store values from the fourth column
		fourth_column_values = []
		# Flag to start collecting values from the desired sections
		start_collecting = False
		# Read each line of the file
		for line in file:
		    # Check if the line contains the sections of interest
		    if line.strip() == "post_pwropt_base_VHDL": #or line.strip() == "conv2d_m4_v10_reconf_core_inst":
		        start_collecting = True
		        continue
		    # If we're collecting values and the line is not empty
		    if start_collecting and line.strip():
		        # Split the line into elements using spaces or tabs as delimiters
		        elements = line.split()
		        # If the line has at least 4 values, add the value from the fourth column to the list
		        if len(elements) >= 4:
		            fourth_column_values.append(elements[3])
		        else:
		            start_collecting = False  # Stop collecting if there aren't enough values

	#Print the values from the fourth column
	#print(fourth_column_values)
	catapult_report["power_pro"] = {}
	catapult_report["power_pro"]["static"] = fourth_column_values[0]
	catapult_report["power_pro"]["dynamic"] = fourth_column_values[1]
	catapult_report["power_pro"]["total"] = fourth_column_values[2]

def dc_extract_total_cell_area(area_file):
	with open( area_file, 'r') as file:
		text = file.read()
	# Find the value following "Total cell area"
	pattern = r"Total cell area:\s+([\d.]+)"
	match = re.search(pattern, text)
	if match:
		return match.group(1)
	else:
		return None

def dc_extract_power(file_path):
	columns = []
	found_hierarchy = False

	# Open the file and read line by line
	with open(file_path, 'r') as file:
		for line in file:
            # Look for the line containing 'Hierarchy'
			if 'Hierarchy' in line:
				found_hierarchy = True
                # Skip the dashed line
				next(file)
                # Get the line after the dashed line
				columns_line = next(file)
				columns = columns_line.strip().split()
				break  # Stop reading after getting the columns
	power = { "switch": columns[1], "internal": columns[2], "leakage": columns[3], "total": columns[4] }
	return power

def dc_extract_slack(file_path):

	with open( file_path, 'r') as file:
		file_content = file.read()
	# Using regular expressions to extract the required information
	pattern = r"slack \((.*?)\)\s+(.*?)\n"
	matches = re.findall(pattern, file_content)
	# Extracted list containing status and value
	extracted_list = [(status, value) for status, value in matches]
	worst_status = "MET"
	worst_value = extracted_list[0][1]
	for item in extracted_list:
		if item[0] == "VIOLATED":
			worst_status = "VIOALATED"
		if worst_value > item[1]:
			worst_value = item[1]
	return [ worst_status, worst_value ]

def DC_int_full_report(path):
	
	global catapult_report
	path_now = path + "/gate_synthesis_dc/base_reports"
	if os.path.exists(path_now) and os.path.isdir(path_now):
		catapult_report["dc_int_base"] = {}
		catapult_report["dc_int_base"]["dc_slack"] = dc_extract_slack(path_now+"/report_timing.rep")
		catapult_report["dc_int_base"]["power"] = dc_extract_power(path_now+"/power_report.rep")
		catapult_report["dc_int_base"]["area"] = dc_extract_total_cell_area(path_now+"/area.rep")

	path_now = path + "/gate_synthesis_dc/power_reports"
	if os.path.exists(path_now) and os.path.isdir(path_now):
		catapult_report["dc_int_power"] = {}
		catapult_report["dc_int_power"]["dc_slack"] = dc_extract_slack(path_now+"/report_timing.rep")
		catapult_report["dc_int_power"]["power"] = dc_extract_power(path_now+"/power_report.rep")
		catapult_report["dc_int_power"]["area"] = dc_extract_total_cell_area(path_now+"/area.rep")


def catapult_full_report(path):
	global catapult_report
	catapult_report = {}

	rtl_rpt_report(path)
	power_rpt_report(path)
	DC_int_full_report(path)
	#print( catapult_report )
	return catapult_report
	
def DC_ext_full_report(path):

	global DC_ext_report
	DC_ext_report = {}

	path_now = path + "/reports/reports_"
	if os.path.exists(path_now) and os.path.isdir(path_now):
		DC_ext_report = {}
		DC_ext_report["dc_slack"] = dc_extract_slack(path_now+"/conv2d_m4_v10_reconf.mapped.timing.rpt")
		DC_ext_report["power"] = dc_extract_power(path_now+"/conv2d_m4_v10_reconf.mapped.power.rpt")
		DC_ext_report["area"] = dc_extract_total_cell_area(path_now+"/conv2d_m4_v10_reconf.mapped.area.rpt")	
	#print ( DC_ext_report )
	return DC_ext_report

def innovus_full_report(path):
	return 0
