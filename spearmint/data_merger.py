import json
import os
import glob
import time

last_merge_time = time.time()
merge_interval = 10

default = "fc"

def main(acc_name):
    # Path to the directory containing the JSON files
    directory_path = "results/"
    # Pattern to find all JSON files in the directory tool_chain/results/conv_2025-01-07-14-36-56x499.json
    if acc_name=="fc":
        json_files = glob.glob(os.path.join(directory_path, "fc_2024-10-02-09-46-20x*.json"))
    elif acc_name=="conv":
        json_files = glob.glob(os.path.join(directory_path, "conv_2025-01-07-14-36-56x*.json"))
    else:
        acc_name = default
        json_files = []
        

    # Dictionary to hold the merged data
    merged_data = []
    max_iteration = 0

    # Iterate over each JSON file
    for file_path in json_files:
        try:
            with open(file_path, 'r') as file:
                data = json.load(file)
                # Use the filename as the key in the dictionary
                iteration=int(data["iteration"])
                # checking if current iteration is max
                max_iteration = iteration if iteration > max_iteration else max_iteration
                file_name = os.path.basename(file_path)
                merged_data = merged_data + [ data ]
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON from file {file_path}: {e}")
        except Exception as e:
            print(f"Error processing file {file_path}: {e}")

    # Path to save the merged file
    output_path = f"dumps/{acc_name}.json"

    # Save the merged file
    with open(output_path, 'w') as output_file:
        json.dump(merged_data, output_file)
    print(f" files found : {len(json_files)}, last_file : {max_iteration}")
    print(f"Merged file saved to: {output_path}")
    return output_path


def main_slave(acc_name="fc", force=False):
    global last_merge_time
    if last_merge_time + merge_interval < time.time() or force:
        last_merge_time=time.time()
        return main(acc_name)
        

if __name__ == "__main__":
    main(acc_name="conv")