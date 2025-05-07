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

├── assets/ # Game sprites (T-Rex, obstacles, background, etc.)
├── trex_game.py # Core PyGame-based game implementation
├── trex_env.py # OpenAI Gym-style environment wrapper
├── dqn_agent.py # DQN agent with replay memory and training logic
├── train_dqn.py # Training loop for the DQN agent
├── play_trained_model.py # Visualize agent playing the game
├── dqn_trex_model.pth # (Optional) Saved model checkpoint
└── README.md # This file

yaml
Copy
Edit

---

## 🚀 Installation

### Prerequisites

- Python 3.7+
- pip

### Install Dependencies

```bash
pip install pygame torch numpy
🎮 Play the Game Manually
bash
Copy
Edit
python trex_game.py
Controls
W: Jump

S: Duck

A: Move platform left (gap)

D: Move platform right (gap)

R: Restart after game over

🤖 Train the RL Agent
bash
Copy
Edit
python train_dqn.py
The agent learns over multiple episodes using Q-Learning.

The model will be saved to dqn_trex_model.pth.

👀 Watch the Trained Agent Play
Make sure dqn_trex_model.pth exists (from training) and run:

bash
Copy
Edit
python play_trained_model.py
You can also add a time.sleep(0.015) in the loop for slower playback.

🧠 How It Works
trex_env.py: Converts the PyGame loop into a Gym-style environment with states, actions, rewards.

dqn_agent.py: A PyTorch-based Deep Q-Network with experience replay and target network.

train_dqn.py: The main training loop that interacts with the environment, trains the agent, and saves checkpoints.

play_trained_model.py: Loads the saved model and plays the game in real-time.

🛠️ Future Enhancements
Add convolutional neural network for visual input

Support frame stacking for better temporal understanding

Export gameplay as GIFs or video

Integrate with OpenAI Gym API fully for external RL libraries

Hyperparameter tuning via Optuna or Ray Tune

📜 License
MIT License

🙌 Acknowledgements
Chrome Dino Game inspiration

PyTorch, NumPy, PyGame

vbnet
Copy
Edit
