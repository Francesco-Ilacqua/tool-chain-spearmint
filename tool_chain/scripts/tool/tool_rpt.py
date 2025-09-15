import re
import os
import gzip
import shutil
import debug
import glob
import logging

global catapult_report 
global DC_ext_report 
global innovus_report


def read_report(file_path):
	with open(file_path, 'r') as file:
		report = file.read()
	return report

def n2py(text):
	# Converts number from string to number compatible with Python
	text = f"{text}"
	text = text.strip()  # Reassign the modified string
	text = text.replace(',', '.')  # Reassign the modified string
	return float(text)

def n2tab(text):
	# Converts number from string to number compatible with tab/json
	text = f"{text}"
	text = text.strip()  # Reassign the modified string
	text = text.replace(',', '.')  # Reassign the modified string change , with .
	return float(text)

########################
##catapult_extractors_##
########################
def extract_slack(file_path):
	if os.path.exists(file_path):
		with open(file_path, "r") as file:
				for line in file:
					if "Slack:" in line:
						return  n2tab(line.split()[1])
		return None
	return

def extract_area(file_path):
	if os.path.exists(file_path):
		with open(file_path, "r") as file:
				for line in file:
					if "Total Area Score:" in line:
						#print(line.split()[5])
						return  n2tab(line.split()[5])
		return None
	return

#def extract_latency_throughput(file_path):
#	if os.path.exists(file_path):
#		with open(file_path, "r") as file:
#				for line in file:
#					if "Design Total" in line:
#						#print(line.split()[3], line.split()[4])
#						latency = n2tab(line.split()[3])
#						throughput = n2tab(line.split()[4])
#						return latency, throughput
#		return None, None
#	return None, None

def extract_latency_throughput(path):
	file_path = path + "/../../catapult.log"
	file_path = os.path.abspath(file_path)
		# Dictionary to store the results
	response_dict = { "latency" : {} }
	if not os.path.exists(file_path):
		return None, None
 
	# Open and read the log file
	with open(file_path, 'r') as file:
		lines = file.readlines()

	# Variables to store latency and throughput values
	latency = None
	throughput = None

	# Flags to determine if we are parsing the first or second group of lines
	first_group = False
	second_group = False

	# Patterns to search for latency and throughput values
	#latency_pattern = re.compile('Info: scverify_top/user_tb: Simulation PASSED @ (\d+) ns')
	#throughput_pattern = re.compile(r'Info: scverify_top/Monitor: Throughput: 1 transaction per (\d+) ns')

	for line in lines:
		if 'en_quant_tb_0' in line:
			first_group = True
			second_group = False
			continue
		elif 'en_quant_tb_1' in line:
			first_group = False
			second_group = True
			continue
		elif 'en_quant_tb_end' in line:
			second_group = False
			continue

		# Extracting latency and throughput values
		#latency_match = latency_pattern.search(line)
		#throughput_match = throughput_pattern.search(line)
		
	  
		if "Info: scverify_top/user_tb: Simulation PASSED" in line:
			latency = line.split(" ")[6]
			#print(line)
			#print(latency)

		#if latency_match:
		#	latency = latency_match.group(1)
		#elif throughput_match:
		#	throughput = throughput_match.group(1)

		# Saving the values in the dictionary
		if first_group:
			response_dict['latency']['en_quant_tb_0'] = latency
		elif second_group :
			response_dict['latency']['en_quant_tb_1'] = latency
	#print(response_dict)
	return response_dict['latency']

########################
##cataputl_rpt_readers##
########################
def rtl_rpt_report(path):
	#print(path)
	global catapult_report
	file_path = path+"/"+'rtl.rpt'
	catapult_report["main"] = {}
	catapult_report["main"]["slack"] = extract_slack(file_path) #extract_slack(report)
	catapult_report["main"]["area"] = extract_area(file_path)
	catapult_report["main"]["latency"] = extract_latency_throughput(path)
	#print("Slack: {}".format(slack))
	#print("Area: {}".format(area))
	#print("Latency: {}".format(latency))
	#print("Throughput: {}".format(throughput))

def power_rpt_report(path):
	
	global catapult_report
	file_path = path+"/"+'power.rpt'
	# Open the file in read mode
	if os.path.exists(file_path):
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
		catapult_report["power_pro"]["static"] = n2tab(fourth_column_values[0])
		catapult_report["power_pro"]["dynamic"] = n2tab(fourth_column_values[1])
		catapult_report["power_pro"]["total"] = n2tab(fourth_column_values[2])
	else :
		catapult_report["power_pro"] = None

#################
##dc_extractors##
#################

def dc_extract_total_cell_area(file_path):
	if os.path.exists(file_path):
		with open( file_path, 'r') as file:
			text = file.read()
		# Find the value following "Total cell area"
		pattern = r"Total cell area:\s+([\d.]+)"
		match = re.search(pattern, text)
		if match:
			return n2tab(match.group(1))
		else:
			return None
	else :
		return

def dc_extract_power(file_path):
	columns = []
	found_hierarchy = False
	if os.path.exists(file_path):
		try:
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
			
			# If we found the hierarchy, try to extract power values
			if found_hierarchy:
				try:
					power = {
						"switch": n2tab(columns[1]) if len(columns) > 1 else None,
						"internal": n2tab(columns[2]) if len(columns) > 2 else None,
						"leakage": n2tab(columns[3]) if len(columns) > 3 else None,
						"total": n2tab(columns[4]) if len(columns) > 4 else None
					}
				except IndexError as e:
					#print(f"An error occurred while extracting power data: {e}")
					power = {"switch": None, "internal": None, "leakage": None, "total": None}
			else:
			   power = {"switch": None, "internal": None, "leakage": None, "total": None}
			
			return power
		
		except Exception as e:
			#print(f"An error occurred: {e}")
			return {"switch": None, "internal": None, "leakage": None, "total": None}
	else:
		return {"switch": None, "internal": None, "leakage": None, "total": None}

			

def dc_extract_slack(file_path):
	if os.path.exists(file_path):
		with open( file_path, 'r') as file:
			file_content = file.read()
		# Using regular expressions to extract the required information
		pattern = r"slack \((.*?)\)\s+(.*?)\n"
		matches = re.findall(pattern, file_content)
		# Extracted list containing status and value
		extracted_list = [(status, value) for status, value in matches]
		worst_status = "MET"
		if not extracted_list:
			return [None, None]
		worst_value = extracted_list[0][1]
		for item in extracted_list:
			if item[0] == "VIOLATED":
				worst_status = "VIOALATED"
			if worst_value > item[1]:
				worst_value = item[1]
		return [ worst_status, n2tab(worst_value) ]
	else :
		return [ None, None ]

#####################################
##dc_internal to catapult reporting##
#####################################

def DC_int_full_report(path):
	
	global catapult_report
	path_now = path + "/gate_synthesis_dc/base_reports"
	if os.path.exists(path_now) and os.path.isdir(path_now):
		catapult_report["dc_int_base"] = {}
		catapult_report["dc_int_base"]["dc_slack_status"], catapult_report["dc_int_base"]["dc_slack_valuse"] = dc_extract_slack(path_now+"/report_timing.rep")
		catapult_report["dc_int_base"]["power"] = dc_extract_power(path_now+"/power_report.rep")
		catapult_report["dc_int_base"]["area"] = dc_extract_total_cell_area(path_now+"/area.rep")

	path_now = path + "/gate_synthesis_dc/power_reports"
	if os.path.exists(path_now) and os.path.isdir(path_now):
		catapult_report["dc_int_power"] = {}
		catapult_report["dc_int_power"]["dc_slack_status"], catapult_report["dc_int_power"]["dc_slack_value"] = dc_extract_slack(path_now+"/report_timing.rep")
		catapult_report["dc_int_power"]["power"] = dc_extract_power(path_now+"/power_report.rep")
		catapult_report["dc_int_power"]["area"] = dc_extract_total_cell_area(path_now+"/area.rep")

###########################
##innovus: reporting tool##
###########################

def decompressor(compressed_file, decompressed_file):
	#print(compressed_file)
	with gzip.open(compressed_file, 'rb') as f_in:
		with open(decompressed_file, 'wb') as f_out:
			shutil.copyfileobj(f_in, f_out)
	#print(f"File '{compressed_file}' decompresso in '{decompressed_file}'.")

def find_line_with_keyword(file_name, keyword):
	if os.path.exists(file_name):
		with open(file_name, 'r') as file:
			line_number = 0
			for line in file:
				line_number += 1
				if keyword in line:
					return line
			return f"The keyword '{keyword}' was not found in the file."


def split_string(string, separator):
	return string.split(separator)

def innovus_report_summary(path, compressed_file):
	
	compressed_file = path + "/" + compressed_file
	decompressed_file = path + "/decomp_summary.rpt"
	decompressor( compressed_file, decompressed_file)
	
	global innovus_report
	try:
		keyword = 'WNS'  # Replace with your keyword
		result = find_line_with_keyword(decompressed_file, keyword)
		innovus_report[keyword] = n2tab(split_string(result, "|")[2])
	except:
		pass

	try:
		keyword = 'TNS'  # Replace with your keyword
		result = find_line_with_keyword(decompressed_file, keyword)
		innovus_report[keyword] = n2tab(split_string(result, "|")[2])
	except:
		pass

	try:
		keyword = 'Violating Paths'  # Replace with your keyword
		result = find_line_with_keyword(decompressed_file, keyword)
		innovus_report[keyword] = n2tab(split_string(result, "|")[2])
	except:
		pass

	try:
		keyword = 'All Paths'  # Replace with your keyword
		result = find_line_with_keyword(decompressed_file, keyword)
		innovus_report[keyword] = n2tab(split_string(result, "|")[2])
	except:
		pass

	try:
		keyword = 'Density'  # Replace with your keyword
		result = find_line_with_keyword(decompressed_file, keyword)
		result = (float(split_string(result, " ")[1][:-2])/100)
		innovus_report[keyword] = n2tab((round(result, 5)))
	except:
		pass

def innovus_report_area(path):

	global innovus_report
	path = path + "/output/report/report_gate.rpt"
	gates_value = None
	area_value = None
	# Splitting the text by whitespace and iterating through each word
	if os.path.exists(path):
		with open(path, 'r') as file:
			for line in file:
				if "Gates=" in line:
					for word in line.split()[2:-1]:
						innovus_report[word.split("=")[0]] = n2tab(word.split("=")[1])

def innovus_report_power(path):

	global innovus_report
	path = path + "/output/report/power_report.rpt"
	numeric_values = []
	if os.path.exists(path):
		with open(path, 'r') as file:
			for line in file:
				if line.startswith("Total ("):
					values = line.split()[-4:]  # Takes the last 4 values from the line
					numeric_values.extend(values)  # Adds the values to the list
		innovus_report["power"] = {}
		innovus_report["power"]["internal"] = n2tab(numeric_values[0])
		innovus_report["power"]["switching"] = n2tab(numeric_values[1])
		innovus_report["power"]["total"] = n2tab(numeric_values[2])
		innovus_report["power"]["leakage"] = n2tab(numeric_values[3])

############################
##main_script_report_calls##
############################
def catapult_full_report(path):
	global catapult_report
	catapult_report = {}
	rtl_rpt_report(path)
	power_rpt_report(path)
	DC_int_full_report(path)
	#print(catapult_report)
	return catapult_report
	
def DC_ext_full_report(path):

	global DC_ext_report
	DC_ext_report = {}
 
	path_now = path + "/reports/reports_"
	#print( path_now, "\n")
	if os.path.exists(path_now) and os.path.isdir(path_now):
		DC_ext_report = {}
		DC_ext_report["dc_slack_status"], DC_ext_report["dc_slack_value"] = dc_extract_slack(path_now+"/timing.rpt")
		DC_ext_report["power"] = dc_extract_power(path_now+"/power.rpt")
		DC_ext_report["area"] = dc_extract_total_cell_area(path_now+"/area.rpt")	
	#print ( DC_ext_report )
	return DC_ext_report

def innovus_full_report(path):
	
	global innovus_report
	innovus_report = {}
	path_ = path + "/output/postRouteOptTiming"
	if os.path.exists(path_) and os.path.isdir(path_) and os.path.isfile( path_+"/conv2d_m4_v10_reconf_postRoute.summary.gz"):
		innovus_report_summary( path_, "conv2d_m4_v10_reconf_postRoute.summary.gz")
	if os.path.exists(path+"/output/report" ) and os.path.isdir( path+"/output/report" ) and os.path.isfile( path+"/output/report/power_report.rpt"):
		innovus_report_power(path )
	if os.path.exists(path+"/output/report" ) and os.path.isdir( path+"/output/report" ) and os.path.isfile( path+"/output/report/report_gate.rpt"):
		innovus_report_area(path )
	return innovus_report

def innovus_full_report(path):
	
	global innovus_report
	innovus_report = {}
	path_postRouteOptTiming = path + "/output/postRouteOptTiming"
	
	# Check for summary file with wildcard pattern
	summary_file_pattern = os.path.join(path_postRouteOptTiming, "*_postRoute.summary.gz")
	summary_files = glob.glob(summary_file_pattern)
	if summary_files:
		for summary_file in summary_files:
			innovus_report_summary(path_postRouteOptTiming, os.path.basename(summary_file))
	
	# Check for power report
	power_report_path = path + "/output/report/power_report.rpt"
	if os.path.exists(power_report_path) and os.path.isfile(power_report_path):
		innovus_report_power(path)
	
	# Check for area report
	area_report_path = path + "/output/report/report_gate.rpt"
	if os.path.exists(area_report_path) and os.path.isfile(area_report_path):
		innovus_report_area(path)
	#print(innovus_report)
	return innovus_report


#ciao = "/home/thesis/francesco.ilacqua/2_table_man/innovus/CXX_NAME_conv2d_m4_v10_reconf__OUTCH_4__MUL_LIST_gautschi__INCH_4__SRC_DIR_src_conv2d_m4_v10__FREQ_1000/dc_int_rtl_1__s_cata_catapult_script_advanced_conv2d_ccore.tcl__power_pro_1__GOAL_latency/s_dce_concat_dc_base.tcl__saif_en_1__netlist_DCE_rtl.vhdl/inn_src_DC_ext__F_scale_0.5__s_inn_dce__netlist_inn_gate.dc.vhdl"
#print( innovus_full_report( ciao ) )
