import numpy as np
import pandas as pd

STATS = ["mean", "std", "min", "max", "slope"]


def cycle_features(x):
    """x : tableau (n_cycles, n_mesures). Retourne 5 indicateurs par cycle."""
    t = np.arange(x.shape[1])
    slope = np.polyfit(t, x.T, 1)[0]                     # pente de la droite de tendance
    return np.c_[x.mean(1), x.std(1), x.min(1), x.max(1), slope]




def switch_time(x, start=900, end=1100, threshold=170, freq=100):
    """Instant (en s) où la pression passe sous le seuil pendant la chute vers 10 s."""
    zone = x[:, start:end]                       # la zone de la chute
    below = zone < threshold                         # vrai quand la pression est sous le seuil
    first = np.argmax(below, axis=1)           # premier échantillon sous le seuil
    return (start + first) / freq               # converti en secondes depuis le début du cycle


def build_features(raw):
    """Retourne un DataFrame avec les features extraites des signaux bruts."""
    blocks = []
    cols = []
    for name, x in raw.items():
        blocks.append(cycle_features(x))
        cols += [f"{name}_{k}" for k in STATS]
    X = pd.DataFrame(np.hstack(blocks), columns=cols)
    X["PS1_switch_time"] = switch_time(raw["PS1"])
    return X

