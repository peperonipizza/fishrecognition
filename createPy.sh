jupyter nbconvert --to script fish.ipynb --TagRemovePreprocessor.enabled=True --TagRemovePreprocessor.remove_cell_tags='{"ignore"}'
pipreqs .
pip install -r requirements.txt 