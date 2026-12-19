import pytest
from app.sequence_utils import make_mock_genome, encode
from app.parser import iter_chunks, genome_stats, validate_fasta
from app.cpu_baseline import scan_cpu

GUIDE = "GACGTTACCGGATTACAGTC"


def test_chunks_cover_genome(tmp_path):
    fa = make_mock_genome(tmp_path / "g.fa", 250_000)
    n, total = genome_stats(fa)
    assert (n, total) == (1, 250_000)
    chunks = list(iter_chunks(fa, chunk_size=100_000))
    assert len(chunks) == 3
    assert all(len(c) <= 100_000 for _, _, c in chunks)


def test_cpu_baseline_finds_planted_sites(tmp_path):
    fa = make_mock_genome(tmp_path / "g.fa", 200_000, GUIDE, plants=15)
    found = sum(len(scan_cpu(c, encode(GUIDE), 3)) for _, _, c in iter_chunks(fa))
    assert found >= 15


def test_validate_valid_fasta(tmp_path):
    fa = tmp_path / "valid.fa"
    fa.write_text(">test\nACGTACGTNNACGT\n")
    assert validate_fasta(fa) == 1


def test_validate_invalid_dna_characters(tmp_path):
    fa = tmp_path / "invalid.fa"
    fa.write_text(">test\nACGTXYZ\n")
    with pytest.raises(ValueError, match="Invalid DNA characters"):
        validate_fasta(fa)


def test_validate_empty_sequence(tmp_path):
    fa = tmp_path / "empty_sequence.fa"
    fa.write_text(">empty\n")
    with pytest.raises(ValueError, match="Empty sequence"):
        validate_fasta(fa)


def test_validate_empty_fasta_file(tmp_path):
    fa = tmp_path / "empty.fa"
    fa.write_text("")
    with pytest.raises(ValueError, match="No valid FASTA records"):
        validate_fasta(fa)