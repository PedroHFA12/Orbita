import sys
import pygame
import math

# 1. Inicializa o Pygame (Obrigatório)
pygame.init()

# Defina como Largura primeiro, Altura depois (padrão da indústria)
WINDOW_WIDTH = 1250
WINDOW_HEIGHT = 1000
BACKGROUND_COLOR = (0, 0, 0)

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("ORBITA")

clock = pygame.time.Clock()
FPS = 60

class Planet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 25
        self.color = (0,0,150)
        self.trajetoria = [] # <--- NOVO: Lista para guardar o rastro
        
    def draw(self):
        pygame.draw.circle(surface=screen, color=self.color, center=(float(self.x), float(self.y)), radius = self.radius)
        #print("x:", self.x, "y:", self.y)

    def planet_alvo(self):
        self.draw()
        alvo_p = pygame.math.Vector2(int(self.x), int(self.y))
        print(f"posição planeta {alvo_p}")
        return alvo_p
    


    def mover(self, v, gx, gy):
        distancia = math.sqrt((gx**2)+(gy**2))
        Vetorx = (-gy/distancia)*v
        Vetory = (gx/distancia)*v
        
        self.x += Vetorx
        self.y += Vetory

        # Salva a posição atual
        #self.trajetoria.append((self.x, self.y))
        
        # Se a lista tiver mais de 500 pontos, apaga o mais antigo (o primeiro da lista)
        # if len(self.trajetoria) > 500: 
        #     self.trajetoria.pop(0)

    # def desenhar_rastro(self):
    #     # Só desenha se tiver pelo menos 2 pontos na lista
    #     if len(self.trajetoria) > 1:
    #         # screen, cor, fechado(False), lista de pontos, espessura da linha
    #         pygame.draw.lines(screen, (0, 255, 0), False, self.trajetoria, 2)


class Star:
    def __init__(self, x_star, y_star):
        self.x_star = x_star
        self.y_star = y_star
        self.radius_star = 109
        self.color_star = (150,0,0)

    def draw_star(self):
        pygame.draw.circle(surface=screen, color=self.color_star, center=(int(self.x_star), int(self.y_star)), radius=self.radius_star)

    def cria_alvo_s(self):
        self.draw_star()
        alvo_s = pygame.math.Vector2(int(self.x_star), int(self.y_star))
        #print(f"posição estrela {alvo_s}")
        return alvo_s


running = True
planeta = Planet(1000, 500)
star = Star(WINDOW_WIDTH/2, WINDOW_HEIGHT/2)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND_COLOR)

    # 1. Desenha o rastro primeiro
    #planeta.desenhar_rastro()

    xy_s = star.cria_alvo_s()
    
    xy_p = planeta.planet_alvo()

    #calculo de Velocidade orbital
    #v = √(G·M/r)
    escala = math.pow(254558.4412271571, 3)
    G = ((6.674)*math.pow(10, -11))
    M = ((1.9891)*math.pow(10, 30))/ escala

    #devemos calcular os pontos de gx e gy (direções da estrela para o planeta)
    gx = planeta.x - star.x_star   # quanto o planeta está à direita/esquerda da estrela
    gy = planeta.y - star.y_star   # quanto o planeta está acima/abaixo da estrela

    #com isso podemos calcular a distância |v| = √(a² + b²)
    distancia = math.sqrt((gx**2)+(gy**2))/escala
    print(f"distancia: {distancia}")

    #e finalmente realizar a fórmula da velocidade orbital 
    velocidade = (math.sqrt((G+M)/distancia))/escala
    print(velocidade)

    #print(f"dx {gx}, dy {gy}")
    planeta.mover(velocidade, gx, gy)

     # 2. Calcula o ângulo em radianos e converte para graus
    # Usamos -dy porque no Pygame o eixo Y cresce para baixo (invertido da matemática comum)
    # angulo = math.degrees(math.atan2(-gy, gx))

    Ms = ((1.9891)*math.pow(10, 30))/ escala
    Mt = ((5.9722)*math.pow(10, 24))
    Fg = G*((Ms*Mt)/math.pow(distancia, 2))
    print(f"Fg: {Fg}")

    v = math.sqrt((G*Ms)/distancia)/escala
    print(f"velocidade real: {v}")

    pi = 3.1415
    a = math.pow(1.496, math.pow(10, -11))

    T = (2*pi*(math.sqrt(math.pow(a, 3)/G*Ms))/escala)*0.76
    print(f"T: {T}")

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()