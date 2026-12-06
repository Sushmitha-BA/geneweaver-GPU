"""Shared-memory CUDA kernel (Week 4 optimisation)."""
import numpy as np
from .config import GUIDE_LENGTH
from .gpu_kernel import GPU_AVAILABLE, scan_chunk

L = GUIDE_LENGTH

if GPU_AVAILABLE:
    from numba import cuda

    @cuda.jit
    def _scan_shared(chunk, guide, max_mm, out):
        s_guide = cuda.shared.array(L, dtype=np.uint8)   # fast on-chip memory
        if cuda.threadIdx.x < L:
            s_guide[cuda.threadIdx.x] = guide[cuda.threadIdx.x]
        cuda.syncthreads()
        i = cuda.grid(1)
        if i >= out.shape[0]:
            return
        out[i] = -1
        if chunk[i + L + 1] != 2 or chunk[i + L + 2] != 2:
            return
        mm = 0
        for j in range(L):
            if chunk[i + j] != s_guide[j]:
                mm += 1
        if mm <= max_mm:
            out[i] = mm


def scan_chunk_shared(chunk, guide, max_mm):
    if not GPU_AVAILABLE:                  # no GPU -> same answer via fallback
        return scan_chunk(chunk, guide, max_mm)
    n = chunk.shape[0] - L - 2
    d_out = cuda.to_device(np.full(n, -1, dtype=np.int8))
    _scan_shared[(n + 255) // 256, 256](cuda.to_device(chunk),
                                        cuda.to_device(guide), max_mm, d_out)
    out = d_out.copy_to_host()
    return [(int(i), int(out[i])) for i in np.nonzero(out >= 0)[0]]