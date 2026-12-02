"""Environnement de jeu Rocket League (RLGym v2 + RocketSim).

Ce fichier définit :
  1. Ce que l'IA VOIT en entrée      (`MonObservation`)
  2. Comment démarre chaque épisode  (`MonSpawn`)
  3. L'assemblage de l'arène         (`creer_environnement`)

Contrat obligatoire pour la Vue 3D de RL Forge :
  - Garder le nom de fonction `creer_environnement(render: bool = False)`
  - Elle doit retourner une instance `RLGym` (avec `RocketSimEngine`).
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

import numpy as np
from rlgym.api import AgentID, ObsBuilder, RLGym, StateMutator
from rlgym.rocket_league.api import GameState


class MonObservation(ObsBuilder[AgentID, np.ndarray, GameState, Tuple[str, int]]):
    """Transforme l'état physique du jeu (`GameState`) en vecteur numérique pour votre modèle."""

    def get_obs_space(self, agent: AgentID) -> Tuple[str, int]:
        """Doit retourner `("real", taille_du_vecteur)`."""
        raise NotImplementedError("À implémenter : taille du vecteur d'observation.")

    def reset(
        self,
        agents: List[AgentID],
        initial_state: GameState,
        shared_info: Dict[str, Any],
    ) -> None:
        """Appelé au début de chaque épisode (optionnel)."""
        pass

    def build_obs(
        self,
        agents: List[AgentID],
        state: GameState,
        shared_info: Dict[str, Any],
    ) -> Dict[AgentID, np.ndarray]:
        """Doit retourner un dictionnaire `{agent_id: vecteur_numpy_float32}`.

        Données disponibles dans `state` :
          - `state.ball` : position, linear_velocity, angular_velocity
          - `state.cars[agent]` : physics (position, forward, up, right, linear_velocity,
            angular_velocity), boost_amount, on_ground, can_flip, ball_touches, team_num
          - `state.boost_pad_timers` : état des 34 pads de boost
        """
        raise NotImplementedError("À implémenter : construire le vecteur d'entrée de l'IA.")


class MonSpawn(StateMutator[GameState]):
    """Place la balle et la/les voiture(s) au début de chaque épisode."""

    def apply(self, state: GameState, shared_info: Dict[str, Any]) -> None:
        """Modifie `state.ball` et `state.cars` en place.

        Rappel RLGym : `car.physics.euler_angles` suit l'ordre `[pitch, yaw, roll]`.
        """
        raise NotImplementedError("À implémenter : positions et vitesses de départ.")


def creer_environnement(render: bool = False) -> RLGym:
    """Assemble et retourne l'environnement RLGym + RocketSim.

    Éléments à brancher dans `RLGym(...)` :
      - `state_mutator`     : ex. MutatorSequence(FixedTeamSizeMutator(...), MonSpawn())
      - `obs_builder`       : MonObservation()
      - `action_parser`     : parseur transformant la sortie du modèle en 8 inputs manette
                              [throttle, steer, pitch, yaw, roll, jump, boost, handbrake]
      - `reward_fn`         : MaRecompense() (voir `recompenses.py`)
      - `termination_cond`  : quand un épisode se termine (ex. GoalCondition())
      - `truncation_cond`   : timeout max / sans touche
      - `transition_engine` : RocketSimEngine()
    """
    raise NotImplementedError("À implémenter : retourner l'instance RLGym(...).")
