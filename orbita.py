import sys
import pygame
import math

# 1. Inicializa o Pygame (Obrigatório)
pygame.init()

# Defina como Largura primeiro, Altura depois (padrão da indústria)
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 1000
BACKGROUND_COLOR = (0, 0, 0)

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("HELLO")

clock = pygame.time.Clock()
FPS = 20

class Planet:
    def __init__(self, x = WINDOW_WIDTH/8, y = WINDOW_HEIGHT/8):
        self.x = x
        self.y = y
        self.radius = 25
        self.color = (0,0,150)
        
    def draw(self):
        pygame.draw.circle(surface=screen, color=self.color, center=(float(self.x), float(self.y)), radius = self.radius)
        #print("x:", self.x, "y:", self.y)

    def planet_alvo(self):
        self.draw()
        alvo_p = pygame.math.Vector2(int(self.x), int(self.y))
        print(f"posição planeta {alvo_p}")
        return alvo_p
    


    def mover(self, v, gx, gy):
            #com isso sabemos a primeira linha (distancia) cujo o calculo é |v| = √(a² + b²)
            distancia = math.sqrt((gx**2)+(gy**2))
            #a perpendicular da distância é representado com esses valores (-gy, gx) que podem ser usados para calular os novos vetores de x e y
            #uma vez que estamos calculando essas bostas de vetores x e y, devemos dividir cada valor da perpendicular pela distancia (R da orbita) e multiplicar pela velocidade
            Vetorx = (-gy/distancia)*v
            Vetory = (gx/distancia)*v
            #adicionamos esses novos valores às posições de x e y antigas
            self.x += Vetorx
            self.y += Vetory


class Star:
    def __init__(self, x_star, y_star):
        self.x_star = x_star
        self.y_star = y_star
        self.radius_star = 50
        self.color_star = (150,0,0)

    def draw_star(self):
        pygame.draw.circle(surface=screen, color=self.color_star, center=(int(self.x_star), int(self.y_star)), radius=self.radius_star)

    def cria_alvo_s(self):
        self.draw_star()
        alvo_s = pygame.math.Vector2(int(self.x_star), int(self.y_star))
        print(f"posição estrela {alvo_s}")
        return alvo_s


if __name__ == '__main__':
    running = True
    planeta = Planet(250, 250)
    star = Star(WINDOW_WIDTH/2, WINDOW_HEIGHT/2)
    while running:
        for event in pygame.event.get():
            # CORREÇÃO: O correto é pygame.QUIT, não event.QUIT
            if event.type == pygame.QUIT:
                running = False

        screen.fill(BACKGROUND_COLOR)

        xy_s = star.cria_alvo_s()
        
        xy_p = planeta.planet_alvo()

        #calculo de Velocidade orbital
        #v = √(G·M/r)
        G = 1000
        M = 1000

        #devemos calcular os pontos de gx e gy (direções da estrela para o planeta)
        gx = planeta.x - star.x_star   # quanto o planeta está à direita/esquerda da estrela
        gy = planeta.y - star.y_star   # quanto o planeta está acima/abaixo da estrela

        #com isso podemos calcular a distância |v| = √(a² + b²)
        distancia = math.sqrt((gx**2)+(gy**2))

        #e finalmente realizar a fórmula da velocidade orbital 
        velocidade = math.sqrt((G+M)/distancia)

        print(f"dx {gx}, dy {gy}")
        planeta.mover(velocidade, gx, gy)

        # 2. Calcula o ângulo em radianos e converte para graus
        # Usamos -dy porque no Pygame o eixo Y cresce para baixo (invertido da matemática comum)
        angulo = math.degrees(math.atan2(-gy, gx))


        pygame.display.update()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()



