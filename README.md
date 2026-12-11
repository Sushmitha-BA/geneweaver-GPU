# GeneWeaver - GPU-Accelerated CRISPR Off-Target Scanner (Web App)

Infotact Solutions | Python Development internship | 

Team: Sushmitha B A 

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
  ## 1. Project Overview

GeneWeaver is a CRISPR off-target scanning system developed to identify unintended DNA sequences that may match a given guide RNA.

The application accepts a FASTA genome file and a 20-base guide sequence. It scans both forward and reverse DNA strands, identifies matching sites using the NGG PAM rule, calculates mismatch scores, and classifies potential off-target sites based on severity.

The scanning engine supports Numba CPU execution and NVIDIA CUDA GPU execution when compatible GPU hardware is available.

**Live Website:** https://geneweaver-gpu.onrender.com

**API Documentation:** https://geneweaver-gpu.onrender.com/docs

## 2. Features

- FASTA genome file parsing and chunk processing using BioPython.
- 20-base guide RNA validation.
- Forward and reverse strand scanning.
- NGG PAM sequence identification.
- Pure-Python CPU baseline implementation.
- Numba parallel CPU scanning.
- NVIDIA CUDA GPU kernel support.
- CUDA shared-memory kernel implementation.
- Dask-based threaded chunk scheduling with multiple-GPU support.
- Mismatch counting and off-target severity classification.
- FastAPI REST API.
- SQLite database for storing jobs and results.
- Genome analysis results with mismatch positions and scores.

## 3. Technology Stack

- Python
- FastAPI
- Numba
- CUDA
- NumPy
- BioPython
- Dask
- SQLite
- HTML, CSS and JavaScript
- Pytest

## 4. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/api/health` | Check API status and active backend |
| POST | `/api/analyze` | Upload and analyze a FASTA genome |
| GET | `/api/jobs` | View analysis jobs |
| GET | `/api/jobs/{job_id}` | View a particular job |
| GET | `/api/jobs/{job_id}/results` | Retrieve analysis results |

## 5. Testing and Benchmark

- Test command: `python -m pytest -q`
- Test result: 8 tests passed.
- Benchmark command: `python -m app.benchmark`
- Genome size: 500,000 bases.
- Active benchmark backend: Numba CPU.
- Measured speedup: approximately 71.0x compared with the pure-Python CPU baseline.

Note: CUDA GPU performance was not measured in this benchmark run.

## 6. Running the Project Locally

Install dependencies:

```bash
pip install -r requirements.txt

``
