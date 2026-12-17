from math import factorial
import numpy as np

from karten_mc.fisher_yates import fisher_yates, naive_shuffle
from karten_mc.gsr import eulerian, riffle_batch, rising_sequences


def test_eulerian_summe():
    assert sum(eulerian(6)) == factorial(6)


def test_riffle_einmal_hoechstens_zwei_sequenzen():
    rng = np.random.default_rng(7)
    decks = np.tile(np.arange(52, dtype=np.int16), (200, 1))
    gemischt = riffle_batch(decks, rng)
    assert rising_sequences(gemischt).max() <= 2
    assert np.array_equal(np.sort(gemischt, axis=1), decks)


def test_shuffles_erhalten_alle_karten():
    rng = np.random.default_rng(7)
    basis = np.tile(np.arange(10, dtype=np.int16), (50, 1))
    for fn in (naive_shuffle, fisher_yates):
        erg = fn(basis.copy(), rng)
        assert np.array_equal(np.sort(erg, axis=1), basis)
