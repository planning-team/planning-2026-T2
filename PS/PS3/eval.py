import numpy as np
import gymnasium as gym
import torch
from policy import Net_IL, expert_policy


def evaluate_policy(policy, env_name='CartPole-v1', episodes=30, max_steps=500):
    env = gym.make(env_name)
    policy.eval()
    success_lengths = []
    for ep in range(episodes):
        obs, _ = env.reset()
        for t in range(max_steps):
            state_tensor = torch.from_numpy(obs).float().unsqueeze(0)
            with torch.no_grad():
                logits = policy(state_tensor)
                a = 0
                if logits.item()>0:
                    a = 1
            # -------------------
            obs, _, terminated, truncated, _ = env.step(a)
            if terminated or truncated:
                break
        success_lengths.append(t+1)   # number of timesteps survived
    avg_len = np.mean(success_lengths)
    print(f'Avg episode length over {episodes} runs: {avg_len:.1f}')
    return avg_len

