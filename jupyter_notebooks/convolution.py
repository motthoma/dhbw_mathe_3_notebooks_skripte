import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

tau = np.linspace(-5, 8, 2000)
t = np.linspace(-4, 7, 500)
dtau = tau[1] - tau[0]


def f(t):
    return np.where((t >= 0) & (t <= 2), 1.0, 0.0)


# def g(t):
#     return np.where((t >= 0) & (t <= 3), 1 - t / 3, 0.0)


# Faltungskern: Greensche Funktion exp(-t)
def g(t):
    return np.exp(-np.maximum(t, 0)) * (t >= 0)


# Faltungsintegral numerisch berechnen
def convolution(t):
    return np.sum(f(tau) * g(t - tau)) * dtau


h = np.array([convolution(ti) for ti in t])

# Abbildung erstellen
fig, ax = plt.subplots(3, 1, figsize=(10, 8))
fig.subplots_adjust(hspace=0.5, bottom=0.15)


def update(t0):

    for a in ax:
        a.clear()

    shifted = g(t0 - tau)
    product = f(tau) * shifted
    integral = convolution(t0)

    # 1. Funktionen
    ax[0].plot(tau, f(tau), label=r"$f(\tau)$")
    ax[0].plot(tau, shifted, label=r"$g(t-\tau)$")
    ax[0].set_title("Spiegeln und Verschieben")
    ax[0].set_xlabel(r"$\tau$")
    ax[0].set_ylim(-0.1, 1.2)
    ax[0].legend(loc="upper right")

    # 2. Produkt und Integrationsfläche
    ax[1].plot(tau, product)
    ax[1].fill_between(tau, 0, product, alpha=0.4)
    ax[1].set_title(
        rf"Produkt: $f(\tau)g(t-\tau)$, "
        rf"Integral = {integral:.2f}"
    )
    ax[1].set_xlabel(r"$\tau$")
    ax[1].set_ylim(-0.1, 1.2)

    # 3. Ergebnis der Faltung
    mask = t <= t0
    ax[2].plot(t[mask], h[mask], linewidth=2)
    ax[2].plot(t0, integral, "ro")
    ax[2].axvline(t0, linestyle="--", alpha=0.5)
    ax[2].set_title(r"Faltung $(f*g)(t)$")
    ax[2].set_xlabel(r"$t$")
    ax[2].set_ylim(-0.1, max(h) * 1.2)

    for a in ax:
        a.set_xlim(-4, 7)
        a.grid(alpha=0.3)

    fig.canvas.draw_idle()


# Schieberegler
slider_ax = fig.add_axes([0.2, 0.05, 0.65, 0.03])
slider = Slider(slider_ax, "t", -4, 7, valinit=-2)
slider.on_changed(update)

update(-2)
plt.show()
