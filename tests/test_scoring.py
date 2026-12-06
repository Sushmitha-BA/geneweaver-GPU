from app.scoring import score_hit

G = "GACGTTACCGGATTACAGTC"


def test_perfect_match_scores_100():
    assert score_hit(G, G + "AGG")[0] == 100.0


def test_pam_proximal_mismatch_is_penalised_more():
    far = G[:1] + ("T" if G[1] != "T" else "A") + G[2:]
    near = G[:18] + ("T" if G[18] != "T" else "A") + G[19:]
    assert score_hit(G, far + "AGG")[0] > score_hit(G, near + "AGG")[0]
        