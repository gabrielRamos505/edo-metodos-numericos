import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def animar_metodo(data, metodo="Euler", intervalo=800):
    t_vals = [p[0] for p in data]
    y_vals = [p[1] for p in data]

    fig, ax = plt.subplots(facecolor="#222222")
    ax.set_facecolor("#222222")
    ax.tick_params(colors="white")
    ax.set_xlabel("t", color="white")
    ax.set_ylabel("y(t)", color="white")
    ax.set_title(f"Simulación paso a paso - {metodo}", color="white")

    linea, = ax.plot([], [], marker="o", color="white")

    def update(i):
        linea.set_data(t_vals[:i], y_vals[:i])
        return linea,

    ani = FuncAnimation(fig, update, frames=len(data), interval=intervalo)
    plt.show()
    return ani
