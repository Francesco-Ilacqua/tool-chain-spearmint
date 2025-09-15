import subprocess

# Lista di comandi Bash da eseguire
comandi_bash = [
    "echo 'Hello, World!'",
    "ls -l",
    "pwd"
]

# Esegui i comandi Bash
for comando in comandi_bash:
    output = subprocess.run(comando, shell=True, check=True, stdout=subprocess.PIPE, text=True)
    print(f"Output del comando Bash '{comando}':")
    print(output.stdout)

