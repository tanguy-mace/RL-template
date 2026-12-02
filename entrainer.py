"""Point d'entrée d'entraînement détecté automatiquement par RL Forge.

RL Forge lance ce script sur Lolinux en appliquant automatiquement :
  - l'épinglage CPU (`taskset -c`) et la priorité (`nice -n 10`)
  - le plafond VRAM PyTorch choisi dans l'interface (`torch.cuda.set_per_process_memory_fraction`)
  - les arguments CLI ci-dessous (`--n-proc`, `--minutes`, `--run-name`)

Affichage console pour alimenter automatiquement les courbes SVG de RL Forge :
  - Soit les logs standards de `rlgym-learn` (`PPOMetricsLogger`),
  - Soit une ligne de progression au format :
      [  2.5/30.0 min] steps= 2,000,000 | SPS= 18,000 | return_ep= 12.50 | entropie=3.20
  - Et/ou une ligne d'évaluation au format :
      >>> [Eval | 2.5 min | 2,000,000 steps] Buts: 45.0% | Touches: 95.0% | Tir moy: 68.0 km/h
"""

from __future__ import annotations

import os

# Recommandé quand plusieurs processus parallèles tournent (évite la contention BLAS)
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import argparse

import config


def entrainer(nb_arenes: int, duree_minutes: float, run_name: str) -> None:
    """Boucle principale d'entraînement à coder par l'équipe.

    Bonnes pratiques avec RL Forge :
      1. Utilisez `nb_arenes` pour le parallélisme de simulation (correspond au slider CPU).
      2. Arrêtez proprement après `duree_minutes`.
      3. Interceptez `KeyboardInterrupt` (bouton « Arrêter proprement » = SIGINT) dans un
         `try ... finally:` pour sauvegarder le modèle final dans `config.CHEMIN_MODELE`
         (`exports/model.pt`).
      4. Exportez périodiquement dans `exports/model.pt` pour voir l'IA progresser en direct
         dans la Vue 3D de RL Forge.
    """
    raise NotImplementedError(
        f"À implémenter : boucle d'entraînement (nb_arenes={nb_arenes}, "
        f"duree_minutes={duree_minutes}, run_name={run_name!r})."
    )


def parse_args() -> argparse.Namespace:
    """Interface CLI standard attendue par RL Forge (ne pas renommer ces 3 options)."""
    parser = argparse.ArgumentParser(description="Entraînement IA Rocket League (RL Forge)")
    parser.add_argument("--n-proc", type=int, default=8, help="Nombre de cœurs / arènes parallèles")
    parser.add_argument("--minutes", type=float, default=30.0, help="Durée cible en minutes")
    parser.add_argument("--run-name", type=str, default="mon_run", help="Nom de la session")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config.DOSSIER_EXPORTS.mkdir(parents=True, exist_ok=True)
    entrainer(
        nb_arenes=args.n_proc,
        duree_minutes=args.minutes,
        run_name=args.run_name,
    )


if __name__ == "__main__":
    main()
