import time
import multiprocessing

def custom_load_cpu(percentage):
    while True:
        # Calculate the sleep time to achieve the desired percentage of CPU load
        sleep_time = (1 - percentage / 100.0) * 0.01
        time.sleep(sleep_time)

if __name__ == "__main__":
    # Set your desired CPU load percentage (adjust this value)
    custom_percentage_load = 50

    # Determine the number of available cores
    num_cores = multiprocessing.cpu_count()

    # Create a process for each core
    processes = []
    for _ in range(num_cores):
        process = multiprocessing.Process(target=custom_load_cpu, args=(custom_percentage_load,))
        processes.append(process)
        process.start()

    try:
        # Run for 10 seconds (you can adjust this duration)
        time.sleep(20)
    except KeyboardInterrupt:
        pass
    finally:
        # Terminate all processes
        for process in processes:
            process.terminate()
            process.join()

