"""Configuration globale de votre projet RL Rocket League.

Placez ici vos constantes et hyperparamètres (durée, taille d'observation,
learning rate, poids des récompenses, etc.) pour tout modifier au même endroit.
"""

from pathlib import Path

# Chemins standards utilisés par RL Forge (ne pas déplacer le dossier `exports/`)
DOSSIER_PROJET = Path(__file__).resolve().parent
DOSSIER_EXPORTS = DOSSIER_PROJET / "exports"
CHEMIN_MODELE = DOSSIER_EXPORTS / "model.pt"
DOSSIER_CHECKPOINTS = DOSSIER_PROJET / "checkpoints"
DOSSIER_LOGS = DOSSIER_PROJET / "runs"

# TODO : ajoutez vos propres paramètres ci-dessous
# Exemple :
# TICK_SKIP = 8
# LEARNING_RATE = ...
# POIDS_RECOMPENSES = { ... }
