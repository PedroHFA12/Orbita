#hipotenusa quando tela = quadrado
# from main import WINDOW_HEIGHT, WINDOW_WIDTH
import math
from Orbita.orbita import distancia

WINDOW_HEIGHT = 1000
WINDOW_WIDTH = 1000

if WINDOW_HEIGHT == WINDOW_WIDTH:
    #c = √(a² + b²)
    hip = math.sqrt((WINDOW_HEIGHT**2)+(WINDOW_WIDTH**2))
    print(f"hipotenusa: {hip}")
    diagonal = hip/2
    print(f"diagonal: {diagonal}")

Dr = 180000000
Dp = hip/2

escala = Dr/diagonal
print(f"escala: {escala}")

porcentagem_total = (150000000*100)/Dr

porcentagem_total_Dr = (escala*porcentagem_total)/100

porcentagem_total_Dp = (Dp*porcentagem_total)/100

# print(f"porcentagem_total {porcentagem_total}, porcentagem_total_Dr {porcentagem_total_Dr}, porcentagem_total_Dp {porcentagem_total_Dp}")

x = math.pow(escala, 3)
G = ((6.674)*math.pow(10, -11))
Ms = ((1.9891)*math.pow(10, 30))/ escala
Mt = ((5.9722)*math.pow(10, 24))
Fg = G*((Ms*Mt)/math.pow(distancia, 2))
print(f"Fg: {Fg}")