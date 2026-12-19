from mcp_knowledge_engine.index import PageIndex, make_excerpt, tokenize


def test_single_document_still_scores_above_zero():
    index = PageIndex()
    index.add_document("only.pdf", ["portfolio rebalancing rules"])

    hits = index.search("portfolio", limit=5)

    assert [(hit.doc_id, hit.page) for hit in hits] == [("only.pdf", 1)]
    assert hits[0].score > 0


def test_ranks_page_with_more_occurrences_first():
    index = PageIndex()
    index.add_document("a.pdf", ["latency budget " + "filler words here " * 5, "latency latency latency budget"])

    hits = index.search("latency", limit=5)

    assert [hit.page for hit in hits] == [2, 1]


def test_terms_close_together_rank_above_terms_far_apart():
    index = PageIndex()
    far = "termination " + "unrelated text goes here " * 10 + "notice"
    near = "unrelated text goes here " * 5 + "termination notice " + "unrelated text goes here " * 5
    index.add_document("far.pdf", [far])
    index.add_document("near.pdf", [near])

    hits = index.search("termination notice", limit=5)

    assert [hit.doc_id for hit in hits] == ["near.pdf", "far.pdf"]


def test_keyword_terms_carry_more_weight():
    index = PageIndex()
    index.add_document("a.pdf", ["indemnity applies here"])
    index.add_document("b.pdf", ["warranty applies here"])

    plain = index.search("indemnity warranty", limit=2)
    boosted = index.search("indemnity warranty", limit=2, boosted_terms={"warranty"})

    assert abs(plain[0].score - plain[1].score) < 1e-9
    assert boosted[0].doc_id == "b.pdf"


def test_removing_and_replacing_a_document():
    index = PageIndex()
    index.add_document("a.pdf", ["old wording"])
    index.add_document("a.pdf", ["new wording"])

    assert index.search("old", limit=5) == []
    assert [hit.doc_id for hit in index.search("new", limit=5)] == ["a.pdf"]

    index.remove_document("a.pdf")
    assert index.search("wording", limit=5) == []
    assert index.page_count == 0


def test_stopword_only_query_returns_nothing():
    index = PageIndex()
    index.add_document("a.pdf", ["the cat and the hat"])

    assert index.search("the and", limit=5) == []


def test_tokenize_keeps_unicode_and_digits():
    assert tokenize("Über 3 Ångström-scale C99 x") == ["über", "3", "ångström", "scale", "c99"]


def test_excerpt_highlights_matches_and_marks_clipping():
    text = "intro " * 100 + "the key finding is here " + "outro " * 100

    excerpt = make_excerpt(text, {"finding"}, width=80)

    assert "**finding**" in excerpt
    assert excerpt.startswith("…") and excerpt.endswith("…")
    assert len(excerpt) < 120


def test_excerpt_without_matches_returns_start_of_page():
    assert make_excerpt("short page", {"absent"}, width=80) == "short page"
