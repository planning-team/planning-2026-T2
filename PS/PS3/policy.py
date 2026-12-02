import torch, torch.nn as nn
import numpy as np

def expert_policy(state: np.ndarray) -> int:
    """
    Linear state-feedback controller for CartPole.

    Parameters
    ----------
    state : np.ndarray, shape (4,)
        [cart_position, cart_velocity, pole_angle, pole_velocity]
    Returns
    -------
    action : int
        0 → push left, 1 → push right
    """
    # Gains found by simple pole‑placement / LQR (hard‑coded)
    K = np.array([-2.0, -2.0, 12.0, 3.0])   # tunning them
    torque = np.dot(K, state)
    a = 0
    if torque>0:     # >0 → right, else left
        a = 1
    return a


class Net_IL(nn.Module):
    def __init__(self, input_dim=4, out_dim=1, hidden_dim=64):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_features = input_dim, out_features=hidden_dim),
            nn.ReLU(),
            nn.Linear(in_features = hidden_dim, out_features= out_dim)
        )

    def forward(self, x):
        # x shape: (batch, input_dim)
        return self.net(x)