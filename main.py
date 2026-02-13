import pygame # Motor gráfico
import random

WIDTH, HEIGHT = 150, 50 # Tamanho da tela
SCALE = 9 # Tamanho dos pixels (visual)

pygame.init()

screen = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE)) # Janela
clock = pygame.time.Clock() # Controle de FPS

fire = [] # Cria a matriz
for i in range(HEIGHT):
    linha_nova = [0] * WIDTH # Cria uma linha 
    fire.append(linha_nova)   # Adiciona essa linha na lista principal

# Paleta de cores
palette = [
    (0,0,0), # Preto
    (255,0,0), # Vermelho
    (255,100,0), # Laranja
    (255,200,0), # Amarelo
    (255,255,255) # Branco
]

running = True
while running: # Forma de fazer ele conseguir fechar a pág pt.1
    
    clock.tick(60) # 60 FPS

    for event in pygame.event.get(): # Caso tente fechar, ele fecha a pág pt.2
        if event.type == pygame.QUIT:
            running = False


    for x in range(WIDTH): # Base com a maior intensidade
        fire[HEIGHT-1][x] = len(palette) - 1


    for y in range(HEIGHT-1):
        for x in range(WIDTH): # Percorrendo a matriz
            
            decay = random.randint(0, 1) # Fator aleatório: Pode ou não perder intensidade
            
            below = fire[y+1][x] # Pega o pixel abaixo dele
            new_intensity = max(0, below - decay) # Ele vai diminuir de acordo com o número a baixo e sorte
            # Se o número abaixo for 0, continua 0
            # Se o número abaixo for 4, ele pode abaixar ou não, depende do below
            
            shift = random.randint(-1, 1) # Movimentação aleatória, pode continuar, ir para left ou right
            
            new_x = max(0, min(WIDTH-1, x + shift)) # Evitando erro de índice
            fire[y][new_x] = new_intensity # Adicionando a intensidade na matriz

    # Renderizando as cores
    for y in range(HEIGHT):
        for x in range(WIDTH): # Percorrendo a tela
            
            color = palette[fire[y][x]] #Intensidade -> RGB
            
            pygame.draw.rect( # Desenhando um quadrado (no caso, 9x9)
                screen,
                color,
                (x*SCALE, y*SCALE, SCALE, SCALE)
            )

    pygame.display.flip() # Troca o buffer e mostra outro frame

pygame.quit()
