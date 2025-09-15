import subprocess

# Comando Bash da eseguire
bash_command = "nproc"

# Esegui il comando Bash
result = subprocess.run(bash_command, shell=True, check=True, stdout=subprocess.PIPE, text=True)



# Stampa l'output del comando
print("Output del comando Bash:")
miao = int(result.stdout)
print(miao)
print(type(miao))


