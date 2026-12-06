"""Off-target severity scoring: mismatches close to the PAM hurt most."""
from .config import GUIDE_LENGTH


def mismatch_positions(guide: str, site: str):
    return [i for i in range(GUIDE_LENGTH) if guide[i] != site[i]]


def score_hit(guide: str, site: str):
    """Return (score 0-100, severity label, mismatch positions).
    A mismatch at index j (19 = next to PAM) is penalised 0.1 .. 0.9, so
    PAM-proximal (seed) mismatches lower cutting likelihood the most.
    Higher score = the guide is MORE likely to cut here = more dangerous."""
    mms = mismatch_positions(guide, site)
    score = 100.0
    for j in mms:
        score *= 1 - (0.1 + 0.8 * j / (GUIDE_LENGTH - 1))
    score = round(score, 2)
    label = "High" if score >= 50 else "Medium" if score >= 10 else "Low"
    return score, label, mms