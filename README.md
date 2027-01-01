# Kartendeck per Monte Carlo Simulation

## Frage
1. Wie oft muss ein Deck aus 52 Karten im Gilbert-Shannon-Reeds-Modell (GSR) riffle-gemischt werden, bis die Verteilung der Rising Sequences nahe an der Gleichverteilung liegt (Total-Variation-Distanz, TV, im Vergleich zur exakten Formel nach Bayer & Diaconis 1992)?
2. Wie unterscheidet sich ein naiver Tausch-Algorithmus vom korrekten Fisher-Yates-Verfahren (Validierung bei 3 Karten, Chi-Quadrat-Test bei 52 Karten und Power-Kurve)?

## Reproduzieren
- Python-Version: `3.14.7`
- Pakete installieren: `pip install -r requirements.txt`
- Tests ausführen (im Ordner `projekt_kartendeck`): `python -m pytest`
- Notebook ausführen: `notebooks/01_karten_mischen.ipynb` mit *Kernel neu starten, alle Zellen ausführen* starten (alle Parameter und der Seed liegen in `parameter.toml`).
- Hinweis zur Struktur: Nicht benötigte leere Vorlagenordner (z. B. `data/raw` und `data/interim`) wurden entfernt.

## Ergebnis
- Teil 1: Die simulierte TV-Kurve deckt sich mit der exakten Kurve nach Bayer & Diaconis; ab etwa 7 Riffle-Mischvorgängen fällt die TV unter 0.5 und nähert sich weiter 0. Die Tabelle liegt in `data/processed/ergebnisse_kartendeck_riffle.csv`, die Grafik in `reports/figures/abb9_riffle.png`.
- Teil 2: Bei 3 Karten weicht der naive Algorithmus klar von 1/6 ab (4/27 bzw. 5/27), während Fisher-Yates die Gleichverteilung trifft. Bei 52 Karten zeigt die Power-Kurve für eine verzerrte Karte (z. B. Karte 25) steigende Erkennungsraten, während Fisher-Yates nahe am Niveau von 5 % bleibt (`data/processed/ergebnisse_kartendeck_power.csv`, `reports/figures/abb10_naiv_vs_fisher_yates.png`).

## Modell und Grenzen
- In Teil 1 werden die `a`-Stufen auf denselben `N_DECKS` fortlaufenden Pfaden ausgewertet; die Plug-in-TV überschätzt sehr kleine wahre TV-Werte durch endliches Stichprobenrauschen leicht.
- In Teil 2 sind die 52 Kartenpositionen innerhalb eines Decks abhängig, und die Wiederholungen der Power-Kurve stammen aus einem gemeinsamen Pool der Größe `N_POOL`. Karte 0 bleibt beim naiven Vorwärtstausch exakt gleichverteilt und dient als Kontrast zu verzerrten Karten im Inneren des Decks.

---
# Quellen
- Aldous, D. & Diaconis, P. (1986). Shuffling Cards and Stopping Times. *The American Mathematical Monthly*, 93(5), 333–348.
- Bayer, D. & Diaconis, P. (1992). Trailing the Dovetail Shuffle to its Lair. *The Annals of Applied Probability*, 2(2), 294–313.
- Durstenfeld, R. (1964). Algorithm 235: Random Permutation. *Communications of the ACM*, 7(7), 420.
- Fisher, R. A. & Yates, F. (1938). *Statistical Tables for Biological, Agricultural and Medical Research*. London: Oliver & Boyd.
- Gilbert, E. N. (1955). *Theory of Shuffling*. Technical Memorandum, Bell Laboratories (zitiert nach Bayer & Diaconis, 1992).
- Knuth, D. E. (1997). *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms* (3rd ed.). Addison-Wesley.
- Reeds, J. (1981). Unveröffentlichtes Manuskript (zitiert nach Bayer & Diaconis, 1992).

**Software**
- Harris, C. R. et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362.
- Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Computing in Science & Engineering*, 9(3), 90–95.
- McKinney, W. (2010). Data Structures for Statistical Computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.
- Virtanen, P. et al. (2020). SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python. *Nature Methods*, 17, 261–272.