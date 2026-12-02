import numpy as np
import gymnasium as gym
import tqdm, os
from policy import expert_policy

def collect_expert_data(env_name='CartPole-v1', episodes=100, max_steps=200):
    env = gym.make(env_name)
    states, actions = [], []
    # Documentation at https://gymnasium.farama.org/api/env/
    for ep in tqdm.tqdm(range(episodes), desc='Collecting demos'):
        obs, _ = env.reset()
        for t in range(max_steps):
            a = expert_policy(obs)
            states.append(obs)
            actions.append(a)
            obs, reward, terminated, truncated, _ = env.step(a)
            if terminated or truncated:
                break
    env.close()
    return np.array(states, dtype=np.float32), np.array(actions, dtype=np.int64)
