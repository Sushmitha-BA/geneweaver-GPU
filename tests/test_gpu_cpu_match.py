from app.sequence_utils import make_mock_genome, encode
from app.parser import iter_chunks
from app.cpu_baseline import scan_cpu
from app.gpu_kernel import scan_chunk
from app.gpu_shared import scan_chunk_shared

G = "GACGTTACCGGATTACAGTC"


def test_fast_engines_equal_baseline(tmp_path):
    fa = make_mock_genome(tmp_path / "g.fa", 150_000, G, plants=12)
    g = encode(G)
    for _, _, c in iter_chunks(fa):
        base = sorted(scan_cpu(c, g, 4))
        assert sorted(scan_chunk(c, g, 4)) == base
        assert sorted(scan_chunk_shared(c, g, 4)) == base