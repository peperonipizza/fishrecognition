#!/bin/bash
#SBATCH --partition=regular
#SBATCH --nodes=1
#SBATCH --cpus-per-task=10
#SBATCH --mem=10GB
#SBATCH --time=00:30:00

# start environments and load existing modules
module load Boost.Python-NumPy/1.85.0-gfbf-2024a

# run your Python main code here
python fish.py
