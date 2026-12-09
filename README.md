# GeneWeaver - GPU-Accelerated CRISPR Off-Target Scanner (Web App)

Infotact Solutions | Python Development internship | Team Group No 5

Team: Sushmitha B A (Team Leader), Madhu Bharani, Doddaboina Susmitha

GeneWeaver finds unintended CRISPR "off-target" sites in a genome. Upload a FASTA file, enter a 20-letter guide, and the engine compares the guide with every position of the genome (both strands, NGG PAM) on an NVIDIA GPU through Numba CUDA - or on all CPU cores when no GPU is present.

Live website: https://geneweaver-gpu.onrender.com

## Features

- FASTA parsing and chunking with BioPython
- Pure-Python CPU baseline + Numba CUDA kernel + shared-memory kernel
- Dask scheduler (balances chunks across GPUs)
- PAM-proximity severity scoring (High / Medium / Low)
- FastAPI REST backend + SQLite database
- Website: upload, live progress bar, results table, mismatch highlighting, chart
- Optional Textual terminal dashboard (`python -m app.tui`)