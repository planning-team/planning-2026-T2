"""
Visualize a policy by recording episodes to MP4 videos.

Videos are saved in ./videos/ (the folder is created if missing).
NOTE: env.close() MUST be called at the end, otherwise the MP4 is never
flushed to disk. Also, RecordVideo requires the env to be created with
render_mode='rgb_array'.
"""

import argparse
import os

import gymnasium as gym
import numpy as np
import torch
from gymnasium.wrappers import RecordVideo

from policy import Net_IL, expert_policy


def record_policy_episode(policy, env_name='CartPole-v1', video_folder='videos',
                          episodes=1, max_steps=500, fps=30):
    """Record one or more episodes of `policy` into MP4 videos.

    Parameters
    ----------
    policy : a Net_IL 
        outputs logits that are later transformed into actions
    video_folder : str
        Folder where the MP4s are written (created if missing).
    episodes : int
        Number of episodes to record.
    fps : int
        Frames per second of the output video.

    Returns
    -------
    list[int]
        Length (timesteps survived) of each recorded episode.
    """
    os.makedirs(video_folder, exist_ok=True)
    env = gym.make(env_name, render_mode='rgb_array')
    env = RecordVideo(env, video_folder=video_folder,
                      episode_trigger=lambda episode_id: True,
                      disable_logger=True)
    episode_lengths = []
    policy.eval()
    for _ in range(episodes):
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
        episode_lengths.append(t + 1)
        print(f'Episode finished after {t + 1} timesteps')
    env.close()   # flushes the video files to disk
    print(f'Videos saved to {os.path.abspath(video_folder)}')
    return episode_lengths

def record_expert_episode(env_name='CartPole-v1', video_folder='videos',
                          max_steps=500, fps=30):
    """Record one episode of the expert `policy` into MP4 videos.

    Parameters
    ----------
    general_policy : either a Net_IL or an expert policy.
        There is a callable function policy
    video_folder : str
        Folder where the MP4s are written (created if missing).
    episodes : int
        Number of episodes to record.
    fps : int
        Frames per second of the output video.

    Returns
    -------
    list[int]
        Length (timesteps survived) of each recorded episode.
    """
    os.makedirs(video_folder, exist_ok=True)
    env = gym.make(env_name, render_mode='rgb_array')
    env = RecordVideo(env, video_folder=video_folder,
                      episode_trigger=lambda episode_id: True,
                      disable_logger=True)
    episode_lengths = []
    obs, _ = env.reset()
    for t in range(max_steps):
        a = expert_policy(obs)
        obs, _, terminated, truncated, _ = env.step(a)
        if terminated or truncated:
            break
    episode_lengths.append(t + 1)
    print(f'Episode finished after {t + 1} timesteps')
    env.close()   # flushes the video files to disk
    print(f'Videos saved to {os.path.abspath(video_folder)}')
    return episode_lengths