# Create a fresh virtual environment
python -m venv il_cartpole
source il_cartpole/bin/activate   # on Windows: il_cartpole\Scripts\activate
pip install --upgrade pip
pip install gymnasium numpy torch tqdm matplotlib

pip install "gymnasium[other]" % for video recording

# Reference links for the enviroments
https://gymnasium.farama.org/environments/classic_control/cart_pole/
https://gymnasium.farama.org/api/env/
