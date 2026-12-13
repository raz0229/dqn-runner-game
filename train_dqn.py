import torch
from dqn_agent import DQNAgent

EPISODES = 1000
TARGET_UPDATE = 10


def train():
    # Import here so importing this module does not open a window.
    from trex_env import TRexEnv

    env = TRexEnv()
    state_dim = len(env.reset())
    action_dim = env.action_space

    agent = DQNAgent(state_dim, action_dim)

    for episode in range(EPISODES):
        state = env.reset()
        total_reward = 0
        done = False

        while not done:
            action = agent.act(state)
            next_state, reward, done, _ = env.step(action)
            agent.remember(state, action, reward, next_state, done)
            agent.learn()
            state = next_state
            total_reward += reward
            # Uncomment to visualize every N episodes
            # if episode % 50 == 0: env.render()

        if episode % TARGET_UPDATE == 0:
            agent.update_target()

        if agent.epsilon > agent.epsilon_min:
            agent.epsilon *= agent.epsilon_decay

        print(f"Episode {episode}: Total Reward = {total_reward:.2f}, Epsilon = {agent.epsilon:.2f}")

    torch.save(agent.policy_net.state_dict(), "dqn_trex_model.pth")
    print("Model saved as dqn_trex_model.pth")
    env.close()


if __name__ == "__main__":
    train()
