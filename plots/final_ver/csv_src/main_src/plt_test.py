import matplotlib.pyplot as plt

# Dati di esempio
x = [0, 1, 2, 3, 4]
y1 = [0, 1, 4, 9, 16]
y2 = [0, -1, -4, -9, -16]
y3 = [0, 0.5, 2, 4.5, 8]
y4 = [0, 2, 8, 18, 32]

# Primo subplot (riga 1, colonna 1)
plt.subplot(2, 2, 1)
plt.plot(x, y1, 'r')  # Grafico in rosso
plt.title("Grafico 1")

# Secondo subplot (riga 1, colonna 2)
plt.subplot(2, 2, 2)
plt.plot(x, y2, 'g')  # Grafico in verde
plt.title("Grafico 2")

# Terzo subplot (riga 2, colonna 1)
plt.subplot(2, 2, 3)
plt.plot(x, y3, 'b')  # Grafico in blu
plt.title("Grafico 3")

# Quarto subplot (riga 2, colonna 2)
plt.subplot(2, 2, 4)
plt.plot(x, y4, 'k')  # Grafico in nero
plt.title("Grafico 4")

# Mostra la figura con i subplot
plt.tight_layout()  # Migliora l'aspetto dei grafici
plt.show()
