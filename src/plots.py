import matplotlib.pyplot as plt
from src.data_loader import load_shot

def plot_shot(shot, tmin=-0.1, tmax=0.7):
    c = load_shot(shot, "amc")
    h = load_shot(shot, "amh")
    a = load_shot(shot, "ada")
    fig, ax = plt.subplots(3, 1, figsize=(9, 8), sharex=True)
    ax[0].plot(c["time"], c["plasma_current"]); ax[0].set_ylabel("Ток плазмы")
    for n in ["halo_p2l_1", "halo_p2u_2", "halo_p3l_1"]:
        ax[1].plot(h["time"], h[n], label=n)
    ax[1].set_ylabel("Токи гало"); ax[1].legend(fontsize=8)
    ax[2].plot(a["time"], a["dalpha_integrated"]); ax[2].set_ylabel("D-alpha")
    ax[2].set_xlabel("Время, с"); ax[2].set_xlim(tmin, tmax)
    fig.suptitle(f"Импульс {shot}")
    plt.tight_layout()
    return fig
