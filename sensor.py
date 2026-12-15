import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad


def time_str(hour):
    seconds = round(hour * 3600)
    h, seconds = divmod(seconds, 3600)
    m, s = divmod(seconds, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


hours = np.array([0, 2, 5, 8, 10, 13, 16, 18, 21, 24])
temps = np.array([18, 17, 16, 19, 23, 27, 25, 23, 20, 18])

norm = 22
f = CubicSpline(hours, temps, bc_type="natural")

x = np.linspace(0, 24, 2001)
y = f(x)

candidates = [0, 24]

for i in range(1, len(x) - 1):
    if y[i - 1] > y[i] < y[i + 1]:
        result = minimize_scalar(
            f, bounds=(x[i - 1], x[i + 1]), method="bounded"
        )
        candidates.append(result.x)

    if y[i - 1] < y[i] > y[i + 1]:
        result = minimize_scalar(
            lambda t: -f(t),
            bounds=(x[i - 1], x[i + 1]),
            method="bounded"
        )
        candidates.append(result.x)

min_time = min(candidates, key=f)
max_time = max(candidates, key=f)

avg_temp = quad(f, 0, 24, points=hours[1:-1])[0] / 24

crossings = []

for a, b, ta, tb in zip(x[:-1], x[1:], y[:-1], y[1:]):
    if (ta - norm) * (tb - norm) <= 0:
        result = root_scalar(
            lambda t: f(t) - norm,
            bracket=(a, b),
            method="brentq"
        )

        if not crossings or abs(result.root - crossings[-1]) > 1e-6:
            crossings.append(result.root)

print("Температура по часам:")
for hour in range(24):
    print(f"{hour:02d}:00 — {f(hour):.2f} °C")

print(f"\nМинимум: {f(min_time):.2f} °C в {time_str(min_time)}")
print(f"Максимум: {f(max_time):.2f} °C в {time_str(max_time)}")
print(f"Средняя температура за сутки: {avg_temp:.2f} °C")

print("\nПересечения отметки 22 °C:")
if crossings:
    for t in crossings:
        print(time_str(t))
else:
    print("Пересечений нет")

plt.figure(figsize=(11, 6))

plt.plot(x, y, color="orange", label="Температура")
plt.scatter(hours, temps, color="black", label="Исходные данные", zorder=5)

plt.scatter(min_time, f(min_time),color="blue", s=80, label="Минимум", zorder=6)

plt.scatter(max_time, f(max_time),color="red", s=80, label="Максимум", zorder=6)

plt.axhline(norm, color="green", linestyle="--", label="Норма 22 °C")
plt.scatter( crossings, np.full(len(crossings), norm), color="purple", label="Пересечения нормы", zorder=5)

plt.title("Температура в теплице за сутки")
plt.xlabel("Время, ч")
plt.ylabel("Температура, °C")
plt.xticks(np.arange(0, 25, 2))
plt.xlim(0, 24)
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()