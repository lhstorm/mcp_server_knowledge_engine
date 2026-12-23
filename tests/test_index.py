from mcp_knowledge_engine.index import KeywordIndex, make_excerpt, query_terms, tokenize


def test_single_document_still_scores_above_zero():
    index = KeywordIndex()
    index.add_document("only.pdf", ["portfolio rebalancing rules"])

    hits = index.search("portfolio", limit=5)

    assert [(hit.doc_id, hit.unit) for hit in hits] == [("only.pdf", 0)]
    assert hits[0].score > 0


def test_ranks_unit_with_more_occurrences_first():
    index = KeywordIndex()
    index.add_document("a.pdf", ["latency budget " + "filler words here " * 5, "latency latency latency budget"])

    assert [hit.unit for hit in index.search("latency", limit=5)] == [1, 0]


def test_terms_close_together_rank_above_terms_far_apart():
    index = KeywordIndex()
    far = "termination " + "unrelated text goes here " * 10 + "notice"
    near = "unrelated text goes here " * 5 + "termination notice " + "unrelated text goes here " * 5
    index.add_document("far.pdf", [far])
    index.add_document("near.pdf", [near])

    assert [hit.doc_id for hit in index.search("termination notice", limit=5)] == ["near.pdf", "far.pdf"]


def test_word_forms_match_through_stemming():
    index = KeywordIndex()
    index.add_document("contract.pdf", ["Either party may terminate the agreement."])

    assert [hit.doc_id for hit in index.search("termination of agreements", limit=5)] == ["contract.pdf"]


def test_quoted_phrase_ranks_exact_phrase_first():
    index = KeywordIndex()
    index.add_document("scattered.pdf", ["the period of review and the notice we sent"])
    index.add_document("phrase.pdf", ["we sent a notice period reminder to the team"])

    hits = index.search('"notice period"', limit=5)

    assert hits[0].doc_id == "phrase.pdf"
    assert hits[0].score > 1.5 * hits[1].score


def test_keyword_terms_carry_more_weight():
    index = KeywordIndex()
    index.add_document("a.pdf", ["indemnity applies here"])
    index.add_document("b.pdf", ["warranty applies here"])

    plain = index.search("indemnity warranty", limit=2)
    boosted = index.search("indemnity warranty", limit=2, boosted_terms=set(tokenize("warranty")))

    assert abs(plain[0].score - plain[1].score) < 1e-9
    assert boosted[0].doc_id == "b.pdf"


def test_removing_and_replacing_a_document():
    index = KeywordIndex()
    index.add_document("a.pdf", ["old wording"])
    index.add_document("a.pdf", ["new wording"])

    assert index.search("old", limit=5) == []
    assert [hit.doc_id for hit in index.search("new", limit=5)] == ["a.pdf"]

    index.remove_document("a.pdf")
    assert index.search("wording", limit=5) == []
    assert index.unit_count == 0


def test_question_words_and_stopwords_are_ignored():
    assert query_terms("what is the cat and how does it work") == ["cat", "work"]


def test_tokenize_splits_letters_from_digits_and_keeps_unicode():
    assert tokenize("GPT3 vocabulary of32 Über") == ["gpt", "3", "vocabulari", "32", "über"]


def test_excerpt_highlights_matches_and_marks_clipping():
    text = "intro " * 100 + "the key finding is here " + "outro " * 100

    excerpt = make_excerpt(text, set(tokenize("findings")), width=80)

    assert "**finding**" in excerpt
    assert excerpt.startswith("…") and excerpt.endswith("…")
    assert len(excerpt) < 120


def test_excerpt_without_matches_returns_start_of_text():
    assert make_excerpt("short passage", {"absent"}, width=80) == "short passage"
