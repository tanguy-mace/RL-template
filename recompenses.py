"""Fonction(s) de récompense (Reward Shaping).

Détermine ce qui est récompensé ou pénalisé à chaque pas de simulation.
"""

from __future__ import annotations

from typing import Any, Dict, List

from rlgym.api import AgentID, RewardFunction
from rlgym.rocket_league.api import GameState


class MaRecompense(RewardFunction[AgentID, GameState, float]):
    """Calcule la récompense scalaire de chaque agent à chaque step."""

    def reset(
        self,
        agents: List[AgentID],
        initial_state: GameState,
        shared_info: Dict[str, Any],
    ) -> None:
        """Appelé au début de chaque épisode (utile pour réinitialiser vos variables d'état)."""
        raise NotImplementedError("À implémenter : réinitialisation de la récompense.")

    def get_rewards(
        self,
        agents: List[AgentID],
        state: GameState,
        is_terminated: Dict[AgentID, bool],
        is_truncated: Dict[AgentID, bool],
        shared_info: Dict[str, Any],
    ) -> Dict[AgentID, float]:
        """Doit retourner `{agent_id: float}` pour chaque agent.

        Indices utiles dans `state` :
          - `state.goal_scored` (bool) et `state.scoring_team`
          - `state.ball.position`, `state.ball.linear_velocity`
          - `state.cars[agent].ball_touches`, `state.cars[agent].physics`, etc.
        """
        raise NotImplementedError("À implémenter : calcul des récompenses.")
