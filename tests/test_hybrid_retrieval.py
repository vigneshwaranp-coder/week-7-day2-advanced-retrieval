from src.hybrid_retrieval import rrf, rewrite_query_local, generate_hypothetical_answer_local

def test_rrf_merges_rankings():
    assert rrf([["a", "b"], ["b", "c"]])[0]["id"] == "b"

def test_rrf_weight_changes_order():
    assert rrf([["a"], ["b"]], weights=[0.7, 0.3])[0]["id"] == "a"

def test_rrf_requires_matching_weights():
    try:
        rrf([["a"], ["b"]], weights=[1.0])
    except ValueError:
        return
    raise AssertionError("Expected ValueError")

def test_rewriter_returns_three_variants():
    assert len(rewrite_query_local("wfh rules?")) == 3

def test_rewriter_expands_wfh():
    assert all("work from home" in text for text in rewrite_query_local("wfh rules?"))

def test_hyde_returns_text():
    assert len(generate_hypothetical_answer_local("notice period?")) > 20
