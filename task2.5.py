import numpy as np
import matplotlib
import matplotlib.pyplot as plt
matplotlib.use('TkAgg')

values: np.ndarray = np.array([70, 75, 100, 120, 60, 120, 120, 75, 60, 60, 60, 100, 70, 70, 75, 65, 100, 120, 75, 65])
n = len(values)
unique_values, frequencies = np.unique(values, return_counts=True)
relative_frequencies: np.ndarray = np.array([float(freq)/n for freq in frequencies])

print(f"n: {n}")
print("Уникальные значения:", unique_values)
print("Частоты:", frequencies)
print("Частотности:", relative_frequencies)
cumulative_distribution_function_values = np.array([0.0]*len(unique_values))

for i in range(len(unique_values)):
    cumulative_distribution_function_values[i] = (sum(relative_frequencies.take(range(i+1))))

print("Значения функции распределения: ", cumulative_distribution_function_values)

plt.figure(figsize=(8, 5))
plt.plot(unique_values, frequencies, marker='o', linestyle='-', linewidth=2, markersize=8)
plt.title('Полигон частот')
plt.xlabel('$x_i$')
plt.ylabel('$n_i$')
plt.grid(True, alpha=0.3)
# plt.show()

plt.figure(figsize=(8, 5))
plt.plot(unique_values, relative_frequencies, marker='o', linestyle='-', linewidth=2, markersize=8)
plt.title('Полигон частотностей')
plt.xlabel('$x_i$')
plt.ylabel('$w_i$')
plt.grid(True, alpha=0.3)
# plt.show()

avg = float(sum([x_i * n_i for x_i, n_i in zip(unique_values, frequencies)])) / n
print("Среднее выборочное: ", avg)

variance = float(sum([(x_i - avg)**2 * n_i for x_i, n_i in zip(unique_values, frequencies)])) / n
print("Выборочная дисперсия: ", variance)

corrected_variance = float(n)/(n-1) * variance
print("Исправленная выборочная дисперсия: ", corrected_variance)
