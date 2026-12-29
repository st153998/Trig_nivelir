import math

# исходники
H_nach = 34.68
H_kon = 43.08

D = [174.62, 172.24, 143.11, 147.55, 134.41, 73.81]
kolvo_st = len(D) 

# (градусы, минуты)
KL_pr = [(1, 4), (0, -6), (1, 59), (-1, -14), (3, 4), (0, 53)]
KP_pr = [(-1, -6), (0, 6), (-2, -1), (1, 13), (-3, -4), (0, -51)]
KL_obr = [(0, -27), (0, 28), (-1, -11), (2, 4), (-2, -58), (0, 58)]
KP_obr = [(0, 27), (0, -26), (1, 10), (-2, -4), (2, 58), (0, -58)]

# высоты прибора I и визирования L
I_pr = [1.55, 1.38, 1.32, 1.36, 1.44, 1.35]
L_pr = [2.40, 2.43, 1.80, 2.23, 1.73, 2.61]
I_obr = [1.38, 1.32, 1.36, 1.44, 1.35, 1.53]
L_obr = [2.47, 1.32, 2.99, 2.76, 1.33, 2.64]

# вычисление превышений
h_sred = []
print("1. Промежуточные превышения:")

for k in range(kolvo_st):
    # Углы наклона в радианах
    nu1 = math.radians(((KL_pr[k][0] + KL_pr[k][1]/60) - (KP_pr[k][0] + KP_pr[k][1]/60)) / 2)
    nu2 = math.radians(((KL_obr[k][0] + KL_obr[k][1]/60) - (KP_obr[k][0] + KP_obr[k][1]/60)) / 2)
    
    # Горизонтальные проложения
    d1 = round(D[k] * math.cos(nu1), 2)
    d2 = round(D[k] * math.cos(nu2), 2)
    
    # Прямое и обратное превышения
    h1 = round(round(d1 * math.tan(nu1), 2) + I_pr[k] - L_pr[k], 2)
    h2 = round(round(d2 * math.tan(nu2), 2) + I_obr[k] - L_obr[k], 2)
    
    # Среднее превышение
    h_sr = round((h1 - h2) / 2, 2)
    h_sred.append(h_sr)
    print("Станция", k+1, ": h_пр =", h1, "| h_обр =", h2, "| h_ср =", h_sr)

# 3. невязки
sum_d = sum(D)
sum_h = sum(h_sred)
f_h = round(sum_h - (H_kon - H_nach), 2)
f_dop = round(sum_d / (2500 * math.sqrt(kolvo_st)), 2)

print("\n2. Невязки:")
print("Сумма длин:", sum_d, "м")
print("Сумма превышений:", sum_h, "м")
print("Фактическая невязка:", f_h, "м")
print("Допустимая невязка: +-", f_dop, "м")
if abs(f_h) <= f_dop:
    print("\nНевязка в порядке")
else:
    print("\nНадо перемерить, невязка не в допустимом диапазоне")

# 4. поправки
popravki = [round(-f_h * (d / sum_d), 2) for d in D]
popravki[0] = round(popravki[0] + (-f_h - sum(popravki)), 2)

h_uravn = []
print("\n3. Поправки и уравненные превышения:")
for k in range(kolvo_st):
    h_new = round(h_sred[k] + popravki[k], 2)
    h_uravn.append(h_new)
    print("Сторона", k+1, ": поправка =", popravki[k], "| h_уравн =", h_new)

# 5. конечные высоты
H = [H_nach]
print("\n4. Высоты точек:")
print("Точка 1", ":", H[0], "м")
ы
for k in range(kolvo_st):
    H.append(round(H[k] + h_uravn[k], 2))
    print("Точка", k+2, ":", H[k+1], "м")