"""Dask scheduler: spreads chunks over workers (and over GPUs if >1)."""
import dask
from dask import delayed
from .gpu_kernel import scan_chunk, GPU_AVAILABLE

try:
    from numba import cuda
    N_GPUS = len(cuda.gpus) if GPU_AVAILABLE else 0
except Exception:
    N_GPUS = 0


def _scan_one(n, chunk, guide, max_mm):
    if N_GPUS > 1:
        with cuda.gpus[n % N_GPUS]:
            return scan_chunk(chunk, guide, max_mm)
    return scan_chunk(chunk, guide, max_mm)


def scan_parallel(chunks, guide, max_mm, workers=None):
    """chunks: list of arrays. Returns list of hit-lists (same order)."""
    tasks = [delayed(_scan_one)(n, c, guide, max_mm) for n, c in enumerate(chunks)]
    return list(dask.compute(*tasks, scheduler="threads", num_workers=workers))