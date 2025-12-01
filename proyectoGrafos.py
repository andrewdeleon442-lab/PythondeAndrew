import networkx as nx
import matplotlib.pyplot as plt
plt.ion()

def mostrar_grafo(G, titulo="Grafo"):
    plt.clf()
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_color='yellow', edge_color='black', node_size=800)
    etiquetas = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=etiquetas)
    plt.title(titulo)
    plt.pause(0.5)

def grafo_personalizado():
    tipo = input("¿Desea que el grafo sea dirigido? (s/n): ").strip().lower()
    if tipo == 's':
        G = nx.DiGraph()
    else:
        G = nx.Graph()
    print("Ingrese aristas (ej: A B 5). Escriba 'listo' para terminar.")
    while True:
        entrada = input("Arista: ").strip()
        if entrada.lower() == "listo":
            break
        partes = entrada.split()
        if len(partes) != 3:
            print("Formato incorrecto.")
            continue
        nodo1, nodo2, peso = partes
        try:
            peso = float(peso)
            if nodo1 == nodo2:
                print("No se permiten bucles.")
                continue
            G.add_edge(nodo1, nodo2, weight=peso)
            mostrar_grafo(G)
        except:
            print("Peso inválido.")
    if G.number_of_edges() == 0:
        print("No se ingresaron aristas. Se usará el grafo base.")
        return grafo_base()
    return G

def grafo_base():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A", "B", 4), ("A", "C", 2),
        ("B", "D", 5), ("C", "D", 1),
        ("C", "E", 3), ("E", "F", 2)
    ])
    mostrar_grafo(G, "Grafo Base")
    return G

def colorear_grafo(G):
    colores_disponibles = ['red', 'blue', 'yellow', 'green']
    color_map = nx.coloring.greedy_color(G, strategy='largest_first')
    colores_usados = {}
    for nodo, color in color_map.items():
        colores_usados[nodo] = colores_disponibles[color % len(colores_disponibles)]
    print("Colores asignados:")
    for nodo, color in colores_usados.items():
        print(f"{nodo}: {color}")
    print(f"Número cromático: {len(set(color_map.values()))}")
    plt.clf()
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_color=[colores_usados[n] for n in G.nodes()],
            edge_color='black', node_size=800)
    etiquetas = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=etiquetas)
    plt.title("Grafo Coloreado")
    plt.pause(0.5)

def ruta_dijkstra(G):
    print("Nodos disponibles:", ", ".join(G.nodes()))
    origen = input("Origen: ").strip()
    destino = input("Destino: ").strip()
    if origen not in G or destino not in G:
        print("Nodos inválidos.")
        return
    try:
        ruta = nx.dijkstra_path(G, origen, destino, weight='weight')
        costo = nx.dijkstra_path_length(G, origen, destino, weight='weight')
        print("Ruta óptima:", " -> ".join(ruta))
        print("Costo:", costo)
    except:
        print("No hay ruta entre los nodos seleccionados.")

def ruta_critica(G):
    try:
        if not isinstance(G, nx.DiGraph):
            D = nx.DiGraph(G)
        else:
            D = G
        if not nx.is_directed_acyclic_graph(D):
            print("No se puede calcular ruta crítica: el grafo tiene ciclos.")
            return
        ruta = nx.dag_longest_path(D, weight='weight')
        costo = nx.dag_longest_path_length(D, weight='weight')
        print("Ruta crítica:", " -> ".join(ruta))
        print("Duración total:", costo)
    except:
        print("Error al calcular la ruta crítica.")

def guardar(G):
    nombre = input("Ingrese el nombre del archivo: ").strip()
    if not nombre.endswith(".txt"):
        nombre += ".txt"
    try:
        with open(nombre, 'w') as f:
            f.write("NODOS:\n")
            for nodo in G.nodes():
                f.write(f"{nodo}\n")
            f.write("ARISTAS:\n")
            for u, v, peso in G.edges(data='weight'):
                f.write(f"{u} {v} {peso}\n")
        print(f"Grafo guardado como {nombre}.")
    except:
        print("Error al guardar el grafo.")

def cargar():
    nombre = input("Ingrese el nombre del archivo a cargar: ").strip()
    if not nombre.endswith(".txt"):
        nombre += ".txt"
    try:
        G = nx.Graph()
        with open(nombre, 'r') as f:
            lineas = f.readlines()
        modo = None
        for linea in lineas:
            linea = linea.strip()
            if linea == "NODOS:":
                modo = "nodos"
            elif linea == "ARISTAS:":
                modo = "aristas"
            elif modo == "nodos":
                G.add_node(linea)
            elif modo == "aristas":
                u, v, peso = linea.split()
                G.add_edge(u, v, weight=float(peso))
        mostrar_grafo(G, f"Grafo Cargado: {nombre}")
        return G
    except:
        print("Error al cargar el grafo.")
        return None

def menu():
    print("1. Graficar un grafo con nodos definidos (etiquetado)")
    print("2. Calcular el cromático (inciso 1) - conjunto de colores")
    print("3. Recorrido del grafo (xz) = (ruta óptimaDijkstra, crítica)")
    print("4. Consultar y reconstruir resultados")
    print("5. Salir")

def main():
    G = grafo_base()
    while True:
        menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            print("1. Base  2. Personalizado")
            tipo = input("Opción: ").strip()
            if tipo == "1":
                G = grafo_base()
            elif tipo == "2":
                G = grafo_personalizado()
        elif opcion == "2":
            colorear_grafo(G)
        elif opcion == "3":
            print("1. Ruta óptima (Dijkstra)")
            print("2. Ruta crítica")
            sub = input("Seleccione opción: ").strip()
            if sub == "1":
                ruta_dijkstra(G)
            elif sub == "2":
                ruta_critica(G)
        elif opcion == "4":
            print("1. Guardar grafo")
            print("2. Cargar grafo")
            sub = input("Seleccione opción: ").strip()
            if sub == "1":
                guardar(G)
            elif sub == "2":
                nuevo = cargar()
                if nuevo:
                    G = nuevo
        elif opcion == "5":
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
