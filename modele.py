"""Architecture du modèle d'IA + sauvegarde / chargement / inférence.

Placez ici votre propre classe de modèle (PyTorch ou autre) et vos fonctions
d'export/inférence.

Contrat obligatoire pour la Vue 3D Live de RL Forge :
  - `charger_modele(chemin, device="cpu")` : charge `exports/model.pt` sur CPU
  - `choisir_action(modele, obs, deterministe=True)` :
      prend l'observation d'un agent (`np.ndarray`) et retourne l'action
      attendue par le `action_parser` de `env_jeu.creer_environnement()`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np

import config


class MonModele:
    """Votre architecture de modèle (ex. héritez de `torch.nn.Module`)."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        raise NotImplementedError("À implémenter : définir votre modèle ici.")


def sauvegarder_modele(
    modele: Any,
    chemin: Path | str = config.CHEMIN_MODELE,
    infos: Dict[str, Any] | None = None,
) -> Path:
    """Sauvegarde les poids du modèle dans `exports/model.pt`.

    Conseil RL Forge :
      - Écrivez d'abord dans un fichier `.tmp` puis faites `tmp.replace(chemin)`
        (écriture atomique) pour que la Vue 3D puisse recharger le modèle à chaud
        pendant l'entraînement sans jamais lire un fichier à moitié écrit.
      - Dans `infos`, vous pouvez inclure `timesteps` et `taux_buts_pct` pour le HUD 3D.
    """
    raise NotImplementedError("À implémenter : sauvegarder le modèle dans exports/model.pt.")


def charger_modele(
    chemin: Path | str = config.CHEMIN_MODELE,
    device: str = "cpu",
) -> Tuple[Any, Dict[str, Any]]:
    """Charge un modèle sauvegardé et retourne `(modele, infos)`.

    Note : la Vue 3D de RL Forge appelle cette fonction avec `device="cpu"`
    (0 Mo de VRAM consommé par le viewer).
    """
    raise NotImplementedError("À implémenter : charger le modèle depuis exports/model.pt.")


def choisir_action(
    modele: Any,
    obs: np.ndarray,
    deterministe: bool = True,
) -> np.ndarray:
    """Inférence d'un agent : `obs` -> action passée à `env.step({agent: action})`."""
    raise NotImplementedError("À implémenter : calculer l'action à partir de l'observation.")
