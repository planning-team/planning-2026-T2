# -----------------------------------------------------------------------
# Generate Data
# -----------------------------------------------------------------------
import numpy as np
from data_generation import collect_expert_data
states, actions = collect_expert_data(episodes=5)
np.savez_compressed('expert_data.npz', states=states, actions=actions)
print('Saved', states.shape[0], 'state-action pairs')



# -----------------------------------------------------------------------
# Run the main method to train
# -----------------------------------------------------------------------
from train import train_bc
import torch
bc_model = Net_IL(input_dim=4,out_dim=1)
s,a = np.load('expert_data.npz').values()
bc = train_bc(bc_model, states=s, actions=a,epochs=30)
torch.save(bc.state_dict(), "bc_model.pth")

# -----------------------------------------------------------------------
# Running the evaluation method
# -----------------------------------------------------------------------
from eval import evaluate_policy


# -----------------------------------------------------------------------
# Visualization of the trained policy
# -----------------------------------------------------------------------
from visualize import record_policy_episode
