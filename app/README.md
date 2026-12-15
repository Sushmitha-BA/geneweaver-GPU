# GeneWeaver - GPU-Accelerated CRISPR Off-Target Scanner

**Internship:** Infotact Solutions - Python Development  
**Team:** Group No. 5  
**Project Type:** Python Development and GPU Computing

---

## 1. Project Overview

GeneWeaver is a genome analysis application developed to identify potential CRISPR off-target sites in DNA sequences.

During CRISPR gene editing, a guide RNA directs the editing system towards a particular DNA sequence. Sometimes, similar sequences at other locations may also be matched. These unintended matches are called off-target sites.

GeneWeaver analyzes an uploaded genome FASTA file and compares it with a given 20-base guide sequence. It scans both forward and reverse DNA strands and identifies potential matching sites based on the allowed number of mismatches.

The application uses Numba for optimized computing and supports NVIDIA CUDA GPU acceleration when compatible hardware is available. If GPU computing is unavailable, it uses a Numba CPU fallback.

**Live API:** https://geneweaver-gpu.onrender.com

**API Documentation:** https://geneweaver-gpu.onrender.com/docs

---

## 2. Project Objectives

The main objectives of GeneWeaver are:

- To identify potential CRISPR off-target DNA sequences.
- To process genome sequences in FASTA format.
- To scan both forward and reverse DNA strands.
- To compare DNA sequences using mismatch counting.
- To improve scanning performance using optimized computing.
- To support GPU acceleration through Numba CUDA.
- To provide a CPU fallback when a compatible GPU is unavailable.
- To store analysis jobs and detected results.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API development |
| Uvicorn | Running the FastAPI application |
| BioPython | FASTA file parsing and genome processing |
| NumPy | Numerical and array operations |
| Numba | Optimized CPU and GPU computing |
| CUDA | NVIDIA GPU acceleration |
| Dask | Parallel computing and task scheduling |
| SQLite | Storing analysis jobs and results |
| Textual | Terminal-based user interface |
| Pytest | Automated testing |
| HTML, CSS and JavaScript | Web dashboard |

---

## 4. Main Features

### 4.1 FASTA File Upload
Users can upload genome sequences in `.fa` or `.fasta` format.

### 4.2 Guide RNA Validation
The application accepts a guide sequence containing exactly 20 characters using only A, C, G and T.

### 4.3 Forward and Reverse Strand Scanning
The application scans both forward and reverse-complemented DNA sequences to identify potential matching sites.

### 4.4 Mismatch Detection
Users can specify the maximum number of mismatches allowed during sequence comparison.

### 4.5 GPU Acceleration
The application supports NVIDIA CUDA GPU acceleration through Numba when compatible GPU hardware and software are available.

### 4.6 CPU Fallback
When CUDA is unavailable, the application automatically uses the Numba CPU backend.

### 4.7 Scoring and Severity Classification
Detected sites receive a score based on the number of mismatches.

The application classifies results into three severity levels:

- High: 0-1 mismatches
- Medium: 2-3 mismatches
- Low: More than 3 mismatches

### 4.8 Job and Result Storage
SQLite is used to store analysis jobs and detected off-target results.

### 4.9 REST API
FastAPI provides endpoints to submit genome analysis requests, check backend status and retrieve job information.

---

## 5. System Requirements

- Python 3.10 or later.
- Windows, Linux or macOS.
- Internet connection for accessing the deployed API.
- Required Python packages.
- NVIDIA GPU with compatible CUDA software for GPU acceleration (optional).

A compatible GPU is not required to run the application because the CPU fallback is supported.

---

## 6. Input Requirements

| Input | Requirement |
|---|---|
| Guide sequence | Exactly 20 bases |
| Allowed bases | A, C, G, T |
| Genome file | `.fa` or `.fasta` |
| Maximum file size | 25 MB |
| Maximum mismatches | 0-20 |

Example guide sequence:

`ATGCGTACGTAGCTAGCTAG`

---

## 7. Project Structure

```text
geneweaver-GPU/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── parser.py
│   ├── sequence_utils.py
│   ├── gpu_kernel.py
│   ├── gpu_shared.py
│   ├── scheduler.py
│   ├── benchmark.py
│   └── tui.py
│
├── tests/
│
├── docs/
│
├── web/
│   ├── index.html
│   ├── app.js
│   ├── results.js
│   ├── progress.js
│   └── chart.js
│
├── requirements.txt
├── render.yaml
└── README.md
```

---

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Sushmitha-BA/geneweaver-GPU.git
```

### Step 2: Open the Project Folder

```bash
cd geneweaver-GPU
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Start the Application

```bash
uvicorn app.main:app --reload
```

### Step 5: Open API Documentation

Open the following address in your browser:

http://127.0.0.1:8000/docs

---

## 9. API Endpoints

GeneWeaver provides the following API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the welcome message |
| GET | `/api/health` | Checks API status and active backend |
| POST | `/api/analyze` | Uploads and analyzes a genome |
| GET | `/api/jobs` | Retrieves analysis jobs |
| GET | `/api/jobs/{job_id}` | Retrieves details of a particular job |
| GET | `/api/jobs/{job_id}/results` | Retrieves results for a particular job |

### Genome Analysis Request

The `/api/analyze` endpoint accepts:

- `guide`: 20-base guide sequence.
- `genome`: Uploaded FASTA file.
- `max_mm`: Maximum allowed mismatches.

The API returns the analysis status, active backend, genome statistics and detected off-target results.

---

## 10. Analysis Output

The analysis response includes:

- Job ID.
- Analysis status.
- Uploaded filename.
- Guide sequence.
- Active computing backend.
- Number of FASTA records.
- Total number of genome bases.
- Total detected hits.
- Record name and position.
- DNA strand information.
- Number of mismatches.
- Detected DNA site.
- Matching score.
- Severity classification.
- Mismatch positions.

---

## 11. Computing Architecture

GeneWeaver supports two computing modes.

**CUDA GPU Backend**

Uses Numba CUDA to execute sequence scanning on a compatible NVIDIA GPU.

**Numba CPU Backend**

Provides an optimized CPU implementation when GPU acceleration is unavailable.

The deployed Render service currently uses the Numba CPU backend. GPU performance has also been evaluated separately using an NVIDIA Tesla T4 GPU.

---

## 12. Testing

Automated tests are used to verify important project functionality, including sequence processing, CPU scanning, parsing and scheduler behaviour.

Run the test suite using:

```bash
python -m pytest -q
```

Latest verified test result:

**8 tests passed.**

---

## 13. Deployment

The GeneWeaver API is deployed using Render.

Live API:

https://geneweaver-gpu.onrender.com

API health check:

https://geneweaver-gpu.onrender.com/api/health

Interactive API documentation:

https://geneweaver-gpu.onrender.com/docs

The deployed service uses the Numba CPU backend.

---

## 14. Expected Outcome

GeneWeaver provides a platform for analyzing genome sequences and identifying potential CRISPR off-target sites.

It demonstrates the use of Python programming, biological sequence processing, REST API development, database management, parallel computing and GPU acceleration.

The project also demonstrates how an optimized CPU implementation can provide a fallback when GPU hardware is unavailable.

---

## 15. Conclusion

GeneWeaver combines bioinformatics and high-performance computing to develop a CRISPR off-target scanning application.

It processes FASTA genome files, compares guide sequences against both DNA strands, identifies potential off-target sites and provides detailed analysis results.

Through Numba, CUDA and CPU fallback support, the project demonstrates different approaches to improving computational performance in genome analysis.

**Project Repository:** https://github.com/Sushmitha-BA/geneweaver-GPU

**Live API:** https://geneweaver-gpu.onrender.com