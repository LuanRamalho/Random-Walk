import numpy as np
import matplotlib.pyplot as plt

# Cria um array de passos aleatórios (+1 ou -1) para as direções x e y.
# O array terá a forma (2, 1000), onde a primeira linha é para x e a segunda para y.
steps = np.random.choice([-1, 1], size=(2, 1000))

# Calcula a posição em cada passo através da soma cumulativa (cumsum).
# axis=1 garante que a soma cumulativa é feita ao longo das colunas (ao longo do tempo/passos).
pos = np.cumsum(steps, axis=1)

# Plota o caminho da caminhada aleatória.
# pos[0] são as coordenadas x, pos[1] são as coordenadas y.
plt.plot(pos[0], pos[1], color='lime')

# Remove os eixos (para uma visualização mais limpa do caminho).
plt.axis('off')

# Adiciona um título ao gráfico.
plt.title("Random Walk Path", color='green')

# Mostra o gráfico.
plt.show()