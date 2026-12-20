# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains
(huile d'argan d'Essaouira, poterie de Safi, tapis du Moyen Atlas).

Projet M114 INNIA — Université Hassan 1er, Settat.

## Auteur

Projet réalisé en solo par **Mouncif Abouliz** ([@moncifabouliz-stack](https://github.com/moncifabouliz-stack)).

## Prérequis et qualité

- Python 3.12 ou supérieur.
- Lancer les tests : `python -m pytest`.
- Vérifier la qualité du code : `ruff check .` (et `ruff format --check .` pour le formatage).

## Installation

```bash
git clone https://github.com/moncifabouliz-stack/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```text
soukconnect/   # paquet Python de l'application
tests/         # tests automatisés (pytest)
web/           # page web statique
docs/          # documentation du projet
mesures/       # mesures et relevés (à venir)
IA.md          # journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 — Environnement, structure du projet et Git
- [ ] TP2
- [ ] TP3
- [ ] TP4
- [ ] TP5
- [ ] TP6
- [ ] TP7
- [ ] TP8
