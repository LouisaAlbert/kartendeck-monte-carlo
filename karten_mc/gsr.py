from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import tomllib
import numpy as np


def lade_parameter() -> dict:
    projekt_ordner = Path(__file__).resolve().parents[1]
    pfad = projekt_ordner / "parameter.toml"
    with pfad.open("rb") as datei:
        return tomllib.load(datei)


def riffle_batch(decks, rng):
    """Ein GSR-Riffle-Mischvorgang für viele Decks gleichzeitig.
    Cut ~ Binomial(m, 1/2); danach gleichverteiltes Ineinanderblättern."""
    n_laeufe, m = decks.shape
    k = rng.binomial(m, 0.5, n_laeufe)
    u = rng.random((n_laeufe, m))
    thr = np.sort(u, axis=1)[np.arange(n_laeufe), np.clip(k - 1, 0, None)]
    mask = (u <= thr[:, None]) & (k[:, None] > 0)
    order = np.argsort(~mask, axis=1, kind="stable")
    out = np.zeros_like(decks)
    np.put_along_axis(out, order, decks, axis=1)
    return out


def rising_sequences(decks):
    """Anzahl der Rising Sequences = 1 + Zahl der Stellen i, an denen Karte i+1
    vor Karte i im Deck liegt."""
    pos = np.argsort(decks, axis=1)
    return 1 + (pos[:, 1:] < pos[:, :-1]).sum(axis=1)


def eulerian(m):
    """Eulersche Zahlen: row[k] = Zahl der Permutationen mit k Abstiegen
    = Zahl der Permutationen mit k+1 Rising Sequences."""
    row = [1]
    for s in range(2, m + 1):
        new = [0] * s
        for k in range(s):
            a = row[k] if k < len(row) else 0
            b = row[k - 1] if k >= 1 else 0
            new[k] = (k + 1) * a + (s - k) * b
        row = new
    return row


def gleichverteilung_rising(n_karten):
    eul = eulerian(n_karten)
    return np.array([0.0] + [float(Fraction(e, factorial(n_karten))) for e in eul])


def exact_tv(a, n_karten, eul=None):
    """Exakte TV-Distanz nach a Riffle-Mischvorgängen (Bayer & Diaconis 1992)."""
    a = int(a)
    if eul is None:
        eul = eulerian(n_karten)
    tv = Fraction(0)
    unif = Fraction(1, factorial(n_karten))
    for r in range(1, n_karten + 1):
        p = Fraction(comb(2 ** a + n_karten - r, n_karten), 2 ** (a * n_karten))
        tv += eul[r - 1] * abs(p - unif)
    return float(tv / 2)
