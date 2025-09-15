import tool_folder
import os      
import tool_rpt as rpt


def check_by_code( tool_name, dictionary, code ):
       #returns true if finds code.check file in the folder specified by the dictionary
    if os.path.exists( tool_folder.generic_tool_dir( tool_name, dictionary)+"/"+code ):
        return True
    else:
        return False
  
def search_line( tool_name, dictionary, file_name, target_string):
    file_path = tool_folder.generic_tool_dir( tool_name, dictionary)+"/"+file_name
    #print(file_path)
    if os.path.exists( file_path ):
        with open(file_path, 'r') as file:
            for line_number, line in enumerate(file, start=1):
                if target_string in line:
                    #print("Found '%s' on line %d: %s" % (target_string, line_number, line.strip()))
                    return 0
                    # You can add additional actions here if needed
                    break
            else:
                #print(f"'{target_string}' not found in the log file.")
                return 1
    else:
        return 2 
        #print(f"Error: The file '{file_path}' does not exist.")

def generic_tool_report(tool, dictionary):
    if tool == "catapult":
        path =  tool_folder.generic_tool_dir( tool, dictionary, True)
        return rpt.catapult_full_report(path)
    elif tool == "DC_ext":
        path = tool_folder.generic_tool_dir( tool, dictionary, True)
        return rpt.DC_ext_full_report(path)
    elif tool == "innovus":
        path = tool_folder.generic_tool_dir( tool, dictionary, True)
        return rpt.innovus_full_report(path)
    else:
        print("error tool")

