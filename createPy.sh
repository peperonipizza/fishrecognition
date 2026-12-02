export PATH="$HOME/.local/bin:$PATH"
pip install jupyter
pip install nbconvert
pip install pipreqs

jupyter nbconvert --to script fish.ipynb --TagRemovePreprocessor.enabled=True --TagRemovePreprocessor.remove_cell_tags='{"ignore"}'
pipreqs . --force --mode no-pin
pip install -r requirements.txt 