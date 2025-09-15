import multiprocessing
import time


def lavoro_core(numero):
    print(f"Lavoro nel core {numero}")
    time.sleep(10)
    print(f"finito nel core {numero}")

    

if __name__ == "__main__":
    numero_core = multiprocessing.cpu_count()+2

    processi = []
    for core in range(numero_core):
        processo = multiprocessing.Process(target=lavoro_core, args=(core,))
        processi.append(processo)
        processo.start()

    for processo in processi:
        processo.join()

