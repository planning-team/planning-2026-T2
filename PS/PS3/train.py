import torch, torch.nn as nn
import numpy as np


def train_bc(policy, states, actions, epochs=30, batch_size=64, lr=1e-3):
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    policy = policy.to(device)
    opt = torch.optim.Adam(policy.parameters(), lr=lr)
    criterion = nn.BCEWithLogitsLoss()

    dataset = torch.utils.data.TensorDataset(
        torch.from_numpy(states), torch.from_numpy(actions))
    loader = torch.utils.data.DataLoader(dataset, batch_size=batch_size,
                                         shuffle=True)

    for epoch in range(1, epochs+1):
        policy.train()     # PyTorch sets the training configuration (dropout, norm, etc)
        epoch_loss = 0.0
        for xb, yb in loader:
            xb, yb = xb.to(device), yb.to(device)
            logits = policy(...  #TODO
            loss = criterion(... #TODO
            opt.zero_grad()    # PyTorh clear the gradients
            loss.backward()    # PyTorch computes the gradients of the loss with respect to every parameter that has requires_grad=True
            opt.step()         # Update parameters
            epoch_loss += loss.item() * xb.size(0)
        print(f'Epoch {epoch:02d} - loss: {epoch_loss/len(dataset):.4f}')
    return policy



# Used for Dagger
from data_generation import expert_policy
import gymnasium as gym
from eval import evaluate_policy
from policy import Net_IL

def train_dagger(model, states, actions, env_name='CartPole-v1', iterations=2, episodes_per_iter= 2, max_steps=500, batch_size=64, epochs=30,lr=1e-3):
    
    env = gym.make(env_name)

    # Dagger iterations
    for iteration_id in range(1,iterations+1):

       
    return model
