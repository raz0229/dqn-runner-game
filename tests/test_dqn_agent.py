import numpy as np
import torch

from dqn_agent import DQNAgent, ReplayMemory


def _cpu_agent():
    agent = DQNAgent(4, 2)
    agent.device = torch.device("cpu")
    agent.policy_net.to(agent.device)
    agent.target_net.to(agent.device)
    return agent


def _fill_replay(agent):
    for i in range(agent.batch_size):
        state = np.array([float(i), 0.25, 0.5, 0.75], dtype=np.float32)
        agent.remember(state, i % agent.action_dim, float(i) - 3.0, state + 0.1, i == 0)


def test_replay_sample_shapes():
    memory = ReplayMemory(20)
    for i in range(10):
        state = np.array([float(i), 0.5, 1.5, 2.5], dtype=np.float32)
        memory.push(state, i % 2, float(i), state + 1.0, i % 4 == 0)

    states, actions, rewards, next_states, dones = memory.sample(8)

    assert states.shape == (8, 4)
    assert next_states.shape == (8, 4)
    assert actions.shape == (8,)
    assert rewards.shape == (8,)
    assert dones.shape == (8,)


def test_learn_updates_policy_on_cpu_without_target_gradients():
    torch.manual_seed(0)
    agent = _cpu_agent()
    assert agent.device.type == "cpu"
    assert next(agent.policy_net.parameters()).device.type == "cpu"
    _fill_replay(agent)

    policy_before = [parameter.detach().clone() for parameter in agent.policy_net.parameters()]
    target_before = [parameter.detach().clone() for parameter in agent.target_net.parameters()]

    for _ in range(4):
        agent.learn()
        assert next(agent.policy_net.parameters()).device.type == "cpu"
        for parameter in agent.target_net.parameters():
            assert parameter.grad is None

    policy_changed = any(
        not torch.equal(before, after)
        for before, after in zip(policy_before, agent.policy_net.parameters())
    )
    assert policy_changed
    for before, after in zip(target_before, agent.target_net.parameters()):
        assert torch.equal(before, after)


def test_learn_does_not_change_epsilon():
    agent = _cpu_agent()
    agent.learn()
    assert agent.epsilon == 1.0

    _fill_replay(agent)
    for _ in range(4):
        agent.learn()
    assert agent.epsilon == 1.0
