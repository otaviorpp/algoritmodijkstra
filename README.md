# Algoritmo de Dijkstra

Projeto da faculdade (estrutura de dados): achar a menor distância entre Criciúma e as cidades vizinhas, em Python.

```
python dijkstra.py
python -m unittest
```

Escrito em 2023. Em 2026 ganhou testes, nomes de cidade no resultado e tratamento para cidade sem caminho. As distâncias são as do exercício e têm um [problema conhecido](https://github.com/otaviorpp/algoritmodijkstra/issues): não use como distância real.

## Enunciado

PROBLEMA DO CAMINHO MÍNIMO <br/>
Uma pequena empresa transportadora envia diariamente seu caminhão para diversas
cidades para fazer entregas. A quantidade de cidades visitadas pelo caminhão varia de
acordo com a quantidade e destino das entregas a serem feitas. Sabendo-se
antecipadamente por quantas cidades é necessário passar, o administrador da empresa
consegue planejar um itinerário (rota) que o caminhão deverá seguir para fazer as entregas.
No entanto, para algumas cidades de destino, existem múltiplos caminhos de acesso
a elas. Isso significa que, nem todo itinerário planejado garantirá os menores caminhos a
serem percorridos. Logo, é possível que um planejamento inadequado possa implicar em
maiores distâncias percorridas, maior tempo entre as entregas e maior consumo de
combustível. Isto evidencia maior custo no serviço de entregas e consequentemente,
redução na margem de lucros da empresa.

Um exemplo genérico deste problema pode ser observado no Grafo ilustrado na
Figura 01, onde alguns nós possuem múltiplos caminhos (arestas) de acesso: <br/>
https://www.figma.com/file/mRgkkgzEzwN12oDWV7WyKt/Algoritmo-Dijkstra?type=whiteboard&node-id=0%3A1&t=Ze1G7d2TGzPECtxc-1

Diante deste contexto, o objetivo deste trabalho é implementar o algoritmo de
Dijkstra para demonstrar qual a distância mínima entre a cidade de origem da empresa e
cada uma das demais cidades por onde seu caminhão poderá passar, visando uma solução
ótima que garanta o menor percurso para cada itinerário de entregas planejado.


Instruções:

Implementar em linguagem Python o Grafo elaborado na figura 1. O
algoritmo deverá mostrar a distância mínima entre a cidade da empresa e cada um
dos nós do Grafo. <br/>
Implementar em linguagem Python o algoritmo de Dijkstra aplicado no
Grafo planejado. 
