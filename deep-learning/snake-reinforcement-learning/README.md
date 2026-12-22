# Snake with deep Q-learning

An agent that teaches itself to play Snake, written with PyTorch and Pygame.

## How it works

- The game state is passed to a small linear network that chooses the next move.
- Rewards and past moves are replayed to train it.
- Scores are plotted as it learns.

## Files

| Path | What it holds |
|---|---|
| `agent.py` | Training loop |
| `model.py` | Network and trainer |
| `snake_human.py` | The game |
| `helper.py` | Score plot |
| `model/model.pth` | Saved weights |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/deep-learning/snake-reinforcement-learning"
pip install -r requirements.txt
python agent.py
```

---
[← All projects](../../README.md)
