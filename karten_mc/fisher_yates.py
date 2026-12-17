import numpy as np


def swap(decks, i, j):
    rows = np.arange(decks.shape[0])
    tmp = decks[rows, i].copy()
    decks[rows, i] = decks[rows, j]
    decks[rows, j] = tmp


def naive_shuffle(decks, rng):
    """Fehlerhaft: Position i mit einer beliebigen Position j aus 0..m-1 tauschen."""
    n_laeufe, m = decks.shape
    for i in range(m):
        swap(decks, i, rng.integers(0, m, n_laeufe))
    return decks


def fisher_yates(decks, rng):
    """Korrekt: Position i nur mit einer Position j aus 0..i tauschen (rückwärts)."""
    n_laeufe, m = decks.shape
    for i in range(m - 1, 0, -1):
        swap(decks, i, rng.integers(0, i + 1, n_laeufe))
    return decks


def freq_matrix(pos, n_karten):
    n_pool = pos.shape[0]
    return np.array(
        [np.bincount(pos[:, c], minlength=n_karten) / n_pool for c in range(n_karten)]
    )
