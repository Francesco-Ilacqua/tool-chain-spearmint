import os
import time
import requests
import logging
from tabulate import tabulate
import shutil

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)-8s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

SERVER_URL = 'http://gandalf.polito.it:8001'
upload_dir_path = "/home/thesis/francesco.ilacqua/2_table_man/scripts/tables/sync"
WATCH_DIRECTORY = upload_dir_path

OUTPUT_filter = "/home/thesis/francesco.ilacqua/2_table_man/scripts/tables/loading"
STR_filter = "Req_"

sync_time = 5

def copy_file_with_filter(input_file, output_folder, filter_str):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        logging.info(f"Output folder created: {output_folder}")
    input_file_path = input_file
    file_name = os.path.basename(input_file)
    output_file_path = os.path.join(output_folder, file_name)

    if not (filter_str in file_name):
        logging.info(f"STR mismatch ({filter_str}): {file_name}")
        return

    if not os.path.exists(output_file_path):
        shutil.copy2(input_file_path, output_file_path)
        logging.info(f"File copied: {file_name}")
    else:
        logging.info(f"File already exists: {file_name}")

def upload_file(file_path):
    with open(file_path, 'rb') as f:
        files = {'file': f}
        response = requests.post(SERVER_URL, files=files)
        logging.info(f'Upload {file_path}: {response.status_code}, {response.text}')

def download_files():
    try:
        logging.info("Downloading files from server...")
        response = requests.get(f'{SERVER_URL}/files')
        time.sleep(1)
        response.raise_for_status()
        files = response.json()
        logging.info("Files available on server:")
        
        table_data = []
        for filename, mtime in files.items():
            local_file_path = os.path.join(WATCH_DIRECTORY, filename)

            if os.path.exists(local_file_path):
                local_mtime = os.path.getmtime(local_file_path)
                logging.info(f"{filename} last modified: {local_mtime}")
            else:
                local_mtime = 0
                logging.warning(f"File not found: {local_file_path}")

            if local_mtime + 4*sync_time < mtime:  # Download only if server version is newer
                logging.info(f"Downloading {filename}...")
                download_url = f'{SERVER_URL}/download/{filename}'
                file_response = requests.get(download_url)
                with open(local_file_path, 'wb') as f:
                    f.write(file_response.content)
                copy_file_with_filter(local_file_path, OUTPUT_filter, STR_filter)
                table_data.append([filename, 'Downloading', 'Downloaded successfully'])
            else:
                table_data.append([filename, 'Already up to date', ''])

        print(tabulate(table_data, headers=['Filename', 'Status', 'Remarks'], tablefmt='pretty'))
    except requests.exceptions.RequestException as e:
        logging.error(f"Connection error to server: {e}. Retrying in 15 seconds...")
        time.sleep(sync_time)

def monitor_directory():
    logging.info(f'Monitoring directory: {WATCH_DIRECTORY}')
    already_existing_files = {f: os.path.getmtime(os.path.join(WATCH_DIRECTORY, f)) for f in os.listdir(WATCH_DIRECTORY) if os.path.isfile(os.path.join(WATCH_DIRECTORY, f))}

    try:
        while True:
            time.sleep(1)
            current_files = {f: os.path.getmtime(os.path.join(WATCH_DIRECTORY, f)) for f in os.listdir(WATCH_DIRECTORY) if os.path.isfile(os.path.join(WATCH_DIRECTORY, f))}
            new_files = current_files.keys() - already_existing_files.keys()
            updated_files = {f for f in current_files.keys() if f in already_existing_files and current_files[f] != already_existing_files[f]}

            for file_name in new_files:
                time.sleep(1)
                file_path = os.path.join(WATCH_DIRECTORY, file_name)
                logging.info(f'New file created: {file_path}')
                upload_file(file_path)

            for file_name in updated_files:
                time.sleep(1)
                file_path = os.path.join(WATCH_DIRECTORY, file_name)
                logging.info(f'Updated file detected: {file_path}')
                upload_file(file_path)

            already_existing_files = current_files
            download_files()

            time.sleep(sync_time)

    except KeyboardInterrupt:
        logging.info('Monitoring interrupted.')

if __name__ == "__main__":
    monitor_directory()
