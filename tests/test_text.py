from mcp_knowledge_engine.text import clean_pages, document_title, make_passages


def test_title_prefers_real_metadata():
    assert document_title("Adam: A Method for Stochastic Optimization", ["anything"]) == (
        "Adam: A Method for Stochastic Optimization"
    )


def test_title_skips_placeholder_metadata_and_page_one_boilerplate():
    page = (
        "arXiv:1502.03167v3 [cs.LG] 2 Mar 2015\n"
        "Provided proper attribution is provided, you may reproduce this.\n"
        "Batch Normalization: Accelerating Deep Network Training by\n"
        "Reducing Internal Covariate Shift\n"
        "Sergey Ioffe"
    )

    assert document_title("Microsoft Word - draft.docx", [page]) == (
        "Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift"
    )


def test_title_does_not_swallow_the_author_line():
    page = "Deep Residual Learning for Image Recognition\nKaiming He Xiangyu Zhang Shaoqing Ren Jian Sun"

    assert document_title("", [page]) == "Deep Residual Learning for Image Recognition"


def test_passages_carry_context_for_matching_but_not_for_display():
    passage = make_passages(["Some body text."], words=50, overlap=0, context="A Title")[0]

    assert passage.text == "Some body text."
    assert passage.indexed_text == "A Title\nSome body text."


def test_repairs_ligatures_glyph_names_hyphenation_and_split_capitals():
    page = "ﬁne-tuning and /f_ine control\nmulti-column termi-\nnation\nV ocabulary size\nW HAT IS SCALING"

    cleaned = clean_pages([page])[0]

    assert "fine-tuning and fine control" in cleaned
    assert "termination" in cleaned
    assert "Vocabulary size" in cleaned
    assert "WHAT IS SCALING" in cleaned


def test_drops_headers_footers_and_page_numbers_repeated_across_pages():
    topics = ["apples", "bridges", "comets", "dunes", "engines", "forests"]
    pages = [
        f"Journal of Examples, Vol. 3\nThis page is about {topic}.\nMore about {topic}.\nEven more.\nStill more.\n"
        f"Almost done.\nLast {topic} line.\nPage {n} of 6"
        for n, topic in enumerate(topics, start=1)
    ]

    cleaned = clean_pages(pages)

    assert all("Journal of Examples" not in page for page in cleaned)
    assert all("of 6" not in page for page in cleaned)
    assert "This page is about dunes." in cleaned[3]


def test_short_pages_keep_their_only_line():
    assert clean_pages(["needle"] * 8) == ["needle"] * 8


def test_passages_respect_size_overlap_and_page_breaks():
    sentence = "This sentence has exactly eight words in it."
    pages = [" ".join([sentence] * 10), " ".join([sentence] * 3)]

    passages = make_passages(pages, words=30, overlap=10)

    assert all(p.page_start == p.page_end for p in passages)
    assert [p.page_start for p in passages] == [1, 1, 1, 1, 1, 2]
    first, second = passages[0].text.split(), passages[1].text.split()
    assert len(first) <= 30
    assert first[-8:] == second[:8]


def test_tables_become_their_own_passages_with_the_header_repeated():
    rows = "\n".join(f"| Game {n} | {n}.5 | {n}.9 |" for n in range(12))
    page = (
        "Results are summarised below.\n"
        "Table 3: Scores per game.\n"
        "| Game | PPO | A2C |\n|------|-----|-----|\n"
        f"{rows}\n"
        "The text continues after the table."
    )

    passages = make_passages([page], words=40, overlap=0)

    tables = [p.text for p in passages if "|" in p.text]
    assert len(tables) >= 2
    assert all(t.startswith("Table 3: Scores per game.\n| Game | PPO | A2C |\n|------|") for t in tables)
    assert sum(t.count("| Game ") - 1 for t in tables) == 12
    prose = [p.text for p in passages if "|" not in p.text]
    assert prose == ["Results are summarised below.", "The text continues after the table."]


def test_passages_can_cross_pages_when_asked():
    passages = make_passages(["Start of a thought.", "End of it."], words=50, overlap=0, cross_pages=True)

    assert [(p.page_start, p.page_end) for p in passages] == [(1, 2)]
