# Doom Fire Effect em Python

Implementação do clássico efeito de fogo do Doom usando Python.
Inspirado no algoritmo utilizado no jogo Doom (1993), onde o fogo é simulado através de uma matriz de intensidades que se propagam verticalmente com dissipação e ruído aleatório.

## Sobre o Projeto

Este projeto demonstra:

- Simulação de fogo usando matriz 2D

- Conversão de intensidade para cores (RGB)

- Difusão térmica discreta simplificada

O foco é **didático**: entender como o efeito funciona matematicamente e estruturalmente.

## Como o Algoritmo Funciona
### Matriz de Intensidade

Criamos uma matriz bidimensional:

~~~
fire = [[0] * WIDTH for _ in range(HEIGHT)]
~~~

Cada posição representa a intensidade do fogo naquele pixel.

Exemplo simplificado:

~~~
0 0 0 0 0
0 1 2 1 0
1 3 4 3 1
4 4 4 4 4  ← Fonte do fogo
~~~

### Fonte de Energia

A última linha da matriz é constantemente definida como intensidade máxima:

~~~
for x in range(WIDTH):
    fire[HEIGHT-1][x] = len(palette) - 1
~~~

Isso representa a base infinita do fogo.

Sem essa reposição contínua de energia, o fogo desapareceria.

### Propagação do Fogo

Cada pixel copia o valor do pixel abaixo, aplica um pequeno decaimento e pode se deslocar lateralmente.

~~~
decay = random.randint(0, 1)
below = fire[y+1][x]
new_intensity = max(0, below - decay)
shift = random.randint(-1, 1)
new_x = max(0, min(WIDTH-1, x + shift))
fire[y][new_x] = new_intensity
~~~

Fórmula Matemática Discreta
~~~
I(y,x) = max(0, I(y+1, x+δ) - r)
~~~


Onde:
~~~
δ ∈ {-1, 0, 1}
r ∈ {0, 1}
~~~

Isso gera:

- 🔥 Movimento vertical

- 🌪 Turbulência lateral

- 💨 Dissipação gradual

A intensidade numérica é convertida para RGB usando uma lista:

~~~
palette = [
    (0, 0, 0),
    (255, 0, 0),
    (255, 100, 0),
    (255, 200, 0),
    (255, 255, 255)
]
~~~

Cada valor da matriz serve como índice da paleta.

## Conceitos Envolvidos

- Matrizes 2D

- Autômatos celulares

- Sistemas dinâmicos discretos

- Difusão térmica simplificada

- Renderização gráfica básica


