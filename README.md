# 🦖 T-Rex Runner - Reinforcement Learning Agent with PyGame and DQN

This project is a PyGame-based clone of the Chrome T-Rex Runner game, augmented with a **Deep Q-Network (DQN)** agent that learns to play the game using reinforcement learning.

![Gameplay Screenshot](./assets/screenshot.png)

---

## 📦 Features

- Classic T-Rex Runner gameplay using `pygame`
- Procedural obstacles: cacti, pterodactyls, and dynamic platform gaps
- Progressive difficulty (game speed increases with score)
- Parallax background scrolling
- Duck, jump, and fall mechanics
- Reinforcement learning agent using **Deep Q-Learning (DQN)**
- Save and load model checkpoints
- Replay the game using a trained agent

---

## 🧠 Project Structure

```text
├── assets/                  # Game sprites
├── game.py                  # Core PyGame game
├── trex_env.py              # Environment wrapper
├── dqn_agent.py             # DQN agent, replay memory, and training step
├── train_dqn.py             # Training loop
├── play_trained_model.py    # Watch a saved agent
├── score_manager.py         # Encrypted high score
├── tests/                   # Agent tests, no game window
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### Prerequisites

- Python 3.7+
- pip

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 🎮 Play the Game Manually

```bash
python game.py
```

Controls

- W: Jump
- S: Duck
- A: Move platform left (gap)
- D: Move platform right (gap)
- R: Restart after game over

## 🤖 Train the RL Agent

```bash
python train_dqn.py
```

The agent learns over multiple episodes using Q-Learning.

The model will be saved to dqn_trex_model.pth.

## 👀 Watch the Trained Agent Play

Make sure dqn_trex_model.pth exists (from training) and run:

```bash
python play_trained_model.py
```

You can also add a time.sleep(0.015) in the loop for slower playback.

## 🧠 How It Works

trex_env.py: Converts the PyGame loop into a Gym-style environment with states, actions, rewards.

dqn_agent.py: A PyTorch-based Deep Q-Network with experience replay and target network.

train_dqn.py: The main training loop that interacts with the environment, trains the agent, and saves checkpoints.

play_trained_model.py: Loads the saved model and plays the game in real-time.

## 🛠️ Future Enhancements

Add convolutional neural network for visual input

Support frame stacking for better temporal understanding

Export gameplay as GIFs or video

Integrate with OpenAI Gym API fully for external RL libraries

Hyperparameter tuning via Optuna or Ray Tune

## 📜 License

MIT License

## 🙌 Acknowledgements

Chrome Dino Game inspiration

PyTorch, NumPy, PyGame
