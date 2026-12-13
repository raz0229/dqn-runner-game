import time

import torch
from dqn_agent import QNetwork


def play():
    # Import here so importing this module does not open a window.
    from trex_env import TRexEnv

    env = TRexEnv()
    state_dim = len(env.reset())
    action_dim = env.action_space

    model = QNetwork(state_dim, action_dim)
    model.load_state_dict(torch.load("dqn_trex_model.pth", map_location=torch.device("cpu")))
    model.eval()

    done = False
    state = env.reset()
    total_reward = 0

    while not done:
        env.render()
        state_tensor = torch.FloatTensor(state).unsqueeze(0)
        with torch.no_grad():
            q_values = model(state_tensor)
        action = q_values.argmax().item()

        next_state, reward, done, _ = env.step(action)
        state = next_state
        total_reward += reward
        time.sleep(0.015)

    print(f"Finished. Total score: {total_reward}")
    env.close()


if __name__ == "__main__":
    play()
