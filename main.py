import customtkinter as ctk
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# -----------------------------
# DATOS DEL GRAFO
# -----------------------------

ciudades = [
    "New York", "Boston", "Washington", "Philadelphia", "Chicago",
    "Detroit", "Atlanta", "Miami", "Dallas", "Houston",
    "Denver", "Las Vegas", "Los Angeles", "San Francisco", "Seattle"
]

# Cada conexión tiene: ciudad 1, ciudad 2 y distancia aproximada en kilómetros
conexiones = [
    ("New York", "Boston", 346),
    ("New York", "Philadelphia", 151),
    ("New York", "Washington", 365),
    ("Philadelphia", "Washington", 225),
    ("Philadelphia", "Chicago", 1220),
    ("Washington", "Atlanta", 1030),
    ("Boston", "Detroit", 1140),
    ("Detroit", "Chicago", 455),
    ("Chicago", "Denver", 1610),
    ("Chicago", "Dallas", 1290),
    ("Atlanta", "Miami", 1060),
    ("Atlanta", "Dallas", 1160),
    ("Dallas", "Houston", 385),
    ("Houston", "Miami", 1550),
    ("Dallas", "Denver", 1060),
    ("Denver", "Las Vegas", 1210),
    ("Las Vegas", "Los Angeles", 435),
    ("Los Angeles", "San Francisco", 615),
    ("San Francisco", "Seattle", 1300),
    ("Denver", "San Francisco", 2010),
    ("Las Vegas", "San Francisco", 920),
    ("Seattle", "Denver", 2130)
]

# Crear grafo
grafo = nx.Graph()

for ciudad in ciudades:
    grafo.add_node(ciudad)

for ciudad1, ciudad2, distancia in conexiones:
    grafo.add_edge(ciudad1, ciudad2, weight=distancia)


# -----------------------------
# INTERFAZ
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Ruta óptima entre ciudades")
app.geometry("1100x700")

titulo = ctk.CTkLabel(
    app,
    text="Ruta óptima entre ciudades",
    font=("Arial", 24, "bold")
)
titulo.pack(pady=10)

frame_superior = ctk.CTkFrame(app)
frame_superior.pack(pady=10)

label_origen = ctk.CTkLabel(frame_superior, text="Ciudad de origen:")
label_origen.grid(row=0, column=0, padx=10, pady=10)

combo_origen = ctk.CTkComboBox(frame_superior, values=ciudades, width=200)
combo_origen.grid(row=0, column=1, padx=10, pady=10)
combo_origen.set("New York")

label_destino = ctk.CTkLabel(frame_superior, text="Ciudad de destino:")
label_destino.grid(row=0, column=2, padx=10, pady=10)

combo_destino = ctk.CTkComboBox(frame_superior, values=ciudades, width=200)
combo_destino.grid(row=0, column=3, padx=10, pady=10)
combo_destino.set("Los Angeles")

resultado = ctk.CTkTextbox(app, width=900, height=90, font=("Arial", 15))
resultado.pack(pady=10)

frame_grafo = ctk.CTkFrame(app)
frame_grafo.pack(fill="both", expand=True, padx=20, pady=10)

figura, eje = plt.subplots(figsize=(9, 5))
canvas = FigureCanvasTkAgg(figura, master=frame_grafo)
canvas.get_tk_widget().pack(fill="both", expand=True)

posiciones = {
    "Boston": (-4, 2),
    "New York": (-4, 0),
    "Washington": (-3, -1.5),
    "Philadelphia": (-2, 0),
    "Detroit": (-2.8, 2),
    "Chicago": (-0.5, 0.2),
    "Atlanta": (-1.5, -2.2),
    "Miami": (-1, -4),
    "Dallas": (0.5, -1.2),
    "Houston": (0.5, -3.2),
    "Denver": (2.2, 0.3),
    "Seattle": (3.2, 2),
    "San Francisco": (4.2, 1),
    "Las Vegas": (4.4, -0.8),
    "Los Angeles": (5.8, -0.2)
}


def dibujar_grafo(ruta=None):
    eje.clear()

    nx.draw(
    grafo,
    posiciones,
    ax=eje,
    with_labels=True,
    node_size=1800,
    font_size=6,
    font_weight="bold",
    width=1
)

    etiquetas = nx.get_edge_attributes(grafo, "weight")
    nx.draw_networkx_edge_labels(
        grafo,
        posiciones,
        edge_labels=etiquetas,
        ax=eje,
        font_size=7
    )

    if ruta is not None:
        aristas_ruta = []

        for i in range(len(ruta) - 1):
            aristas_ruta.append((ruta[i], ruta[i + 1]))

        nx.draw_networkx_edges(
            grafo,
            posiciones,
            edgelist=aristas_ruta,
            ax=eje,
            width=4
        )

        nx.draw_networkx_nodes(
            grafo,
            posiciones,
            nodelist=ruta,
            ax=eje,
            node_size=1200
        )

    eje.set_title("Grafo de ciudades")
    eje.axis("off")
    canvas.draw()


def calcular_ruta():
    origen = combo_origen.get()
    destino = combo_destino.get()

    if origen == destino:
        resultado.delete("1.0", "end")
        resultado.insert("end", "La ciudad de origen y destino son iguales.\n")
        return

    try:
        ruta = nx.dijkstra_path(grafo, origen, destino, weight="weight")
        costo = nx.dijkstra_path_length(grafo, origen, destino, weight="weight")

        texto = "Ruta óptima:\n"
        texto += " -> ".join(ruta)
        texto += f"\n\nDistancia total: {costo} km"

        resultado.delete("1.0", "end")
        resultado.insert("end", texto)

        dibujar_grafo(ruta)

    except:
        resultado.delete("1.0", "end")
        resultado.insert("end", "No existe una ruta entre esas ciudades.")


boton = ctk.CTkButton(
    frame_superior,
    text="Calcular ruta",
    command=calcular_ruta,
    width=150
)
boton.grid(row=0, column=4, padx=10, pady=10)

dibujar_grafo()

app.mainloop()
