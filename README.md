# RL-template

Squelette minimal compatible avec **RL Forge** (Lolinux) pour développer votre propre IA Rocket League à partir de zéro.  
Aucun modèle, neurone, observation ou algorithme n'est pré-codé : toute la logique vient de vous.

---

## Architecture minimale

| Fichier | Rôle | Ce que vous devez coder |
| --- | --- | --- |
| `config.py` | Constantes & hyperparamètres | Vos réglages (learning rate, tailles, poids…) |
| `env_jeu.py` | Terrain, entrées & sorties | `MonObservation`, `MonSpawn`, `creer_environnement()` |
| `recompenses.py` | Fonction de récompense | `MaRecompense.reset()` et `get_rewards()` |
| `modele.py` | Votre IA + export/inférence | `MonModele`, `sauvegarder_modele()`, `charger_modele()`, `choisir_action()` |
| `entrainer.py` | Point d'entrée RL Forge | `entrainer(nb_arenes, duree_minutes, run_name)` |
| `exports/` | Modèle exporté | Écrire ici `exports/model.pt` pour la Vue 3D Live |

---

## Contrat avec RL Forge (à conserver)

1. **Lancement depuis le site** : `entrainer.py` reste à la racine et garde les 3 options CLI `--n-proc`, `--minutes`, `--run-name` (détectées automatiquement par RL Forge).
2. **Gestion CPU / VRAM** : gérée automatiquement par Lolinux (`taskset`, `nice`, plafond VRAM PyTorch) — rien à coder de spécial.
3. **Arrêt propre** : gérer `KeyboardInterrupt` (`SIGINT`) dans un bloc `try ... finally:` pour sauvegarder le modèle quand quelqu'un clique sur **Arrêter proprement**.
4. **Vue 3D Live dans le navigateur** :
   - `env_jeu.creer_environnement(render=False)` retourne l'environnement `RLGym` (`RocketSimEngine`)
   - `modele.charger_modele(chemin, device="cpu")` charge `exports/model.pt`
   - `modele.choisir_action(modele, obs, deterministe=True)` retourne l'action pour `env.step(...)`
5. **Courbes live** : affiche tes métriques avec `rlgym-learn` ou au format commenté en haut de `entrainer.py`.

---

## Dépendances déjà installées sur Lolinux

Pas besoin de commit un `.venv` ni `collision_meshes/` : Lolinux fournit déjà `torch` (CUDA 13.0), `RocketSim`, `rlgym` v2, `rlgym-tools`, `rlgym-learn`, `rlgym-learn-algos`, `gymnasium`, `stable-baselines3`, `numpy`, `scipy`, `tensorboard`, `onnx`.
