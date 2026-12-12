# GeneWeaver Test Report

## 1. Test Summary
- Test command: python -m pytest -q
- Result: 8 tests passed.

## 2. Benchmark Configuration
- Genome size: 500,000 bases
- Active backend: numba-cpu
- Benchmark command: python -m app.benchmark

## 3. Benchmark Results

| Measurement | Result |
|---|---:|
| Python CPU baseline | 0.0851 seconds |
| Numba CPU | 0.0019 seconds |
| Measured speedup | 45.4x |
| Matching hits | 20 |
| Hit-count comparison | Passed |

## 4. Conclusion
The Numba CPU implementation was approximately 45.4 times faster than the pure-Python CPU baseline in this benchmark run. Both implementations reported the same number of matching hits.

CUDA GPU execution was not active during this test. GPU performance must be measured separately on supported NVIDIA hardware.

## 5. Limitations
- The benchmark used the Numba CPU backend.
- GPU performance has not been measured in this run.
- The benchmark uses generated mock genome data.
## 6. NVIDIA Tesla T4 GPU Benchmark

- Platform: Google Colab
- GPU: NVIDIA Tesla T4
- CUDA backend: cuda-gpu
- Genome size: 500,000 bases

| Measurement | Result |
|---|---:|
| CPU baseline | 0.0714 seconds |
| CUDA GPU | 0.0063 seconds |
| Measured speedup | 11.2x |
| Hit matching | True |

### GPU Test Results
- GPU Available: True
- Active Backend: cuda-gpu
- Test command: python -m pytest -q
- Result: 8 passed

### Conclusion
The GeneWeaver CUDA implementation executed successfully on an NVIDIA Tesla T4 GPU. It achieved a measured 11.2x speedup over the CPU baseline for this benchmark, with matching hit results.

Performance may vary depending on hardware and workload size.
