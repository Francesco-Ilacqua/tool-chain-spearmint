import re
import os
import gzip
import shutil
import logging
import glob

# Configurazione del logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

global catapult_report 
global DC_ext_report 
global innovus_report

def read_report(file_path):
	with open(file_path, 'r') as file:
		report = file.read()
	return report

def n2py(text):
	text = f"{text}".strip().replace(',', '.')
	return float(text)

def n2tab(text):
	text = f"{text}".strip().replace(',', '.')
	return float(text)

########################
##catapult_extractors_##
########################
def extract_slack(file_path):
	if os.path.exists(file_path):
		with open(file_path, "r") as file:
			for line in file:
				if "Slack:" in line:
					return n2tab(line.split()[1])
	return None

def extract_area(file_path):
	if os.path.exists(file_path):
		with open(file_path, "r") as file:
			for line in file:
				if "Total Area Score:" in line:
					return n2tab(line.split()[5])
	return None

def extract_latency_throughput(path):
	file_path = os.path.abspath(path + "/../../catapult.log")
	response_dict = { "latency" : {} }
	if not os.path.exists(file_path):
		return None, None
 
	with open(file_path, 'r') as file:
		lines = file.readlines()

	latency = None
	first_group = False
	second_group = False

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
		if "Info: scverify_top/user_tb: Simulation PASSED" in line:
			latency = line.split(" ")[6]

		if first_group:
			response_dict['latency']['en_quant_tb_0'] = latency
		elif second_group:
			response_dict['latency']['en_quant_tb_1'] = latency
	
	logging.info("Latency extracted: %s", response_dict['latency'])
	return response_dict['latency']

########################
##cataputl_rpt_readers##
########################
def rtl_rpt_report(path):
	global catapult_report
	file_path = os.path.join(path, 'rtl.rpt')
	catapult_report["main"] = {
		"slack": extract_slack(file_path),
		"area": extract_area(file_path),
		"latency": extract_latency_throughput(path)
	}

def power_rpt_report(path):
	global catapult_report
	file_path = os.path.join(path, 'power.rpt')

	if os.path.exists(file_path):
		with open(file_path, 'r') as file:
			fourth_column_values = []
			start_collecting = False
			for line in file:
				if line.strip() == "post_pwropt_base_VHDL":
					start_collecting = True
					continue
				if start_collecting and line.strip():
					elements = line.split()
					if len(elements) >= 4:
						fourth_column_values.append(elements[3])
					else:
						start_collecting = False
		catapult_report["power_pro"] = {
			"static": n2tab(fourth_column_values[0]),
			"dynamic": n2tab(fourth_column_values[1]),
			"total": n2tab(fourth_column_values[2])
		}
	else:
		catapult_report["power_pro"] = None

#################
##dc_extractors##
#################
def dc_extract_total_cell_area(file_path):
	if os.path.exists(file_path):
		with open(file_path, 'r') as file:
			text = file.read()
		match = re.search(r"Total cell area:\s+([\d.]+)", text)
		if match:
			return n2tab(match.group(1))
	return None

def dc_extract_power(file_path):
	if os.path.exists(file_path):
		try:
			with open(file_path, 'r') as file:
				columns = []
				found_hierarchy = False
				for line in file:
					if 'Hierarchy' in line:
						found_hierarchy = True
						next(file)
						columns_line = next(file)
						columns = columns_line.strip().split()
						break
			if found_hierarchy:
				return {
					"switch": n2tab(columns[1]) if len(columns) > 1 else None,
					"internal": n2tab(columns[2]) if len(columns) > 2 else None,
					"leakage": n2tab(columns[3]) if len(columns) > 3 else None,
					"total": n2tab(columns[4]) if len(columns) > 4 else None
				}
		except Exception as e:
			logging.error("Error extracting power data: %s", e)
	return {"switch": None, "internal": None, "leakage": None, "total": None}

def dc_extract_slack(file_path):
	if os.path.exists(file_path):
		with open(file_path, 'r') as file:
			file_content = file.read()
		matches = re.findall(r"slack \((.*?)\)\s+(.*?)\n", file_content)
		if not matches:
			return [None, None]
		worst_status = "MET"
		worst_value = matches[0][1]
		for item in matches:
			if item[0] == "VIOLATED":
				worst_status = "VIOLATED"
			if worst_value > item[1]:
				worst_value = item[1]
		return [worst_status, n2tab(worst_value)]
	return [None, None]

#####################################
##dc_internal to catapult reporting##
#####################################
def DC_int_full_report(path):
	global catapult_report
	base_path = os.path.join(path, "gate_synthesis_dc/base_reports")
	if os.path.exists(base_path):
		catapult_report["dc_int_base"] = {
			"dc_slack_status": dc_extract_slack(os.path.join(base_path, "report_timing.rep"))[0],
			"dc_slack_value": dc_extract_slack(os.path.join(base_path, "report_timing.rep"))[1],
			"power": dc_extract_power(os.path.join(base_path, "power_report.rep")),
			"area": dc_extract_total_cell_area(os.path.join(base_path, "area.rep"))
		}
  


###########################
##innovus: reporting tool##
###########################
def decompressor(compressed_file, decompressed_file):
	with gzip.open(compressed_file, 'rb') as f_in:
		with open(decompressed_file, 'wb') as f_out:
			shutil.copyfileobj(f_in, f_out)

def find_line_with_keyword(file_name, keyword):
	if os.path.exists(file_name):
		with open(file_name, 'r') as file:
			for line in file:
				if keyword in line:
					return line
	return None

def innovus_report_summary(path, compressed_file):
	global innovus_report
	compressed_file = os.path.join(path, compressed_file)
	decompressed_file = os.path.join(path, "decomp_summary.rpt")
	decompressor(compressed_file, decompressed_file)
	try:
		for keyword in ['WNS', 'TNS', 'Violating Paths', 'All Paths', 'Density']:
			result = find_line_with_keyword(decompressed_file, keyword)
			if result:
				innovus_report[keyword] = n2tab(result.split("|")[2])
	except Exception as e:
		logging.error("Error extracting summary report: %s", e)

def innovus_report_area(path):
	global innovus_report
	path = os.path.join(path, "output/report/report_gate.rpt")
	if os.path.exists(path):
		with open(path, 'r') as file:
			for line in file:
				if "Gates=" in line:
					for word in line.split()[2:-1]:
						innovus_report[word.split("=")[0]] = n2tab(word.split("=")[1])

def innovus_report_power(path):
	global innovus_report
	path = os.path.join(path, "output/report/power_report.rpt")
	if os.path.exists(path):
		with open(path, 'r') as file:
			for line in file:
				if line.startswith("Total ("):
					values = line.split()[-4:]
					innovus_report["power"] = {
						"internal": n2tab(values[0]),
						"switching": n2tab(values[1]),
						"total": n2tab(values[2]),
						"leakage": n2tab(values[3])
					}

############################
##main_script_report_calls##
############################
def catapult_full_report(path):
	global catapult_report
	catapult_report = {}
	rtl_rpt_report(path)
	power_rpt_report(path)
	DC_int_full_report(path)
	logging.info("Catapult report: %s", catapult_report)
	return catapult_report

def DC_ext_full_report(path):
	global DC_ext_report
	DC_ext_report = {}
	DC_int_full_report(path)
	logging.info("DC external report: %s", DC_ext_report)
	return DC_ext_report

def innovus_full_report(path):
	global innovus_report
	innovus_report = {}
	innovus_report_summary(path, "comp_summary.rpt.gz")
	innovus_report_area(path)
	innovus_report_power(path)
	logging.info("Innovus report: %s", innovus_report)
	return innovus_report
