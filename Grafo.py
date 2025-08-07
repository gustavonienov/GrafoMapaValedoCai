import heapq
import tkinter as tk


distancias = {
    "Feliz": {"Vale Real": 10, "S.S do Caí": 23.3, "Alto Feliz": 9.4, "Bom Princípio": 8.4, "Tupandi": 0, "São Vendelino": 0},
    "Vale Real": {"Feliz": 10, "S.S do Caí": 0, "Alto Feliz": 11.4, "Bom Princípio": 0, "Tupandi": 0, "São Vendelino": 0},
    "S.S do Caí": {"Feliz": 23.3, "Vale Real": 0, "Alto Feliz": 0, "Bom Princípio": 12.6, "Tupandi": 0, "São Vendelino": 0},
    "Alto Feliz": {"Feliz": 9.4, "Vale Real": 11.4, "S.S do Caí": 0, "Bom Princípio": 0, "Tupandi": 0, "São Vendelino": 10.4},
    "Bom Princípio": {"Feliz": 8.4, "Vale Real": 0, "S.S do Caí": 12.6, "Alto Feliz": 0, "Tupandi": 8, "São Vendelino": 15.2},
    "Tupandi": {"Feliz": 0, "Vale Real": 0, "S.S do Caí": 0, "Alto Feliz": 0, "Bom Princípio": 8, "São Vendelino": 0},
    "São Vendelino": {"Feliz": 0, "Vale Real": 0, "S.S do Caí": 0, "Alto Feliz": 10.4, "Bom Princípio": 15.2, "Tupandi": 0}
}


def maiscurto(grafo, inicio, fim):
    fila = [(0, inicio)]
    visitados = set()
    anteriores = {cidade: None for cidade in grafo}
    dict_distancias = {cidade: float('inf') for cidade in grafo}
    dict_distancias[inicio] = 0

    while fila:
        distancia_total, atual = heapq.heappop(fila)

        if atual not in visitados:
            visitados.add(atual)

            for vizinho, distancia in grafo[atual].items():
                if distancia != 0 and vizinho not in visitados:
                    nova_distancia = distancia_total + distancia
                    if nova_distancia < dict_distancias[vizinho]:
                        dict_distancias[vizinho] = nova_distancia
                        anteriores[vizinho] = atual
                        heapq.heappush(fila, (nova_distancia, vizinho))

    caminho = []
    cidade = fim
    while cidade != inicio:
        caminho.append(cidade)
        cidade = anteriores[cidade]
    caminho.append(inicio)
    caminho.reverse()

    return caminho, dict_distancias[fim]

def selecionar_cidade(cidade):
    global cidade_inicial, cidade_final
    if cidade_inicial is None:
        cidade_inicial = cidade
    elif cidade_final is None:
        cidade_final = cidade
        caminho, distancia = maiscurto(distancias, cidade_inicial, cidade_final)
        cidade_inicial = None
        cidade_final = None
        canvas.delete("all")  # Limpa o canvas
        desenhar_linhas(caminho)

coordenadas = {
    "Feliz": (350, 350),
    "Vale Real": (550, 180),
    "S.S do Caí": (130, 600),
    "Alto Feliz":(350, 150),
    "Bom Princípio": (200, 400),
    "Tupandi": (80, 350),
    "São Vendelino": (250, 80)
}

def criar_botoes():
    for cidade, (x, y) in coordenadas.items():
        button = tk.Button(root, text=cidade, command=lambda cidade=cidade: selecionar_cidade(cidade))
        button.place(x=x, y=y)

def desenhar_linhas(caminho):
    for cidade, conexoes in distancias.items():
        x, y = coordenadas[cidade]
        raio = 8

        if cidade in caminho:
            canvas.create_oval(x - raio, y - raio, x + raio, y + raio, fill="blue")

        for vizinha, distancia in conexoes.items():
            if distancia > 0:
                x_vizinha, y_vizinha = coordenadas[vizinha]
                cor = "black"
                canvas.create_line(x, y, x_vizinha, y_vizinha, width=2, fill=cor)

root = tk.Tk()
root.geometry("700x700")
root.title("Trajeto mais curto")
canvas = tk.Canvas(root, width=700, height=700)
canvas.pack()


cidade_inicial = None
cidade_final = None


criar_botoes()
root.mainloop()