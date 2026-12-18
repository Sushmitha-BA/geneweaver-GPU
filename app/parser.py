
"""Genomic parser: reads FASTA with BioPython and yields encoded chunks."""

from Bio import SeqIO
from .config import CHUNK_SIZE, CHUNK_OVERLAP
from .sequence_utils import encode


def validate_fasta(fasta_path):
    """Validate FASTA records and DNA sequences."""
    count = 0

    try:
        for rec in SeqIO.parse(str(fasta_path), "fasta"):
            seq = str(rec.seq).upper()

            if not seq:
                raise ValueError(f"Empty sequence found: {rec.id}")

            invalid = set(seq) - set("ACGTN")
            if invalid:
                raise ValueError(
                    f"Invalid DNA characters in {rec.id}: {sorted(invalid)}"
                )

            count += 1

    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Could not read FASTA file: {exc}") from exc

    if count == 0:
        raise ValueError("No valid FASTA records found.")

    return count


def iter_chunks(
    fasta_path,
    chunk_size=CHUNK_SIZE,
    overlap=CHUNK_OVERLAP
):
    """Yield (record_id, offset, encoded_array)."""

    if chunk_size <= overlap:
        raise ValueError("Chunk size must be greater than overlap.")

    step = chunk_size - overlap

    for rec in SeqIO.parse(str(fasta_path), "fasta"):
        seq = str(rec.seq).upper()

        for start in range(0, len(seq), step):
            piece = seq[start:start + chunk_size]

            if len(piece) > overlap:
                yield rec.id, start, encode(piece)

            if start + chunk_size >= len(seq):
                break


def genome_stats(fasta_path):
    """Return (number_of_records, total_bases)."""

    n = 0
    total = 0

    for rec in SeqIO.parse(str(fasta_path), "fasta"):
        n += 1
        total += len(rec.seq)

    return n, total
