"""Search by meaning with the real models. Skipped unless KNOWLEDGE_TEST_MODELS=1, since it downloads ~200 MB."""

import os

import pytest
from conftest import write_pdf

pytestmark = pytest.mark.skipif(
    os.environ.get("KNOWLEDGE_TEST_MODELS") != "1", reason="set KNOWLEDGE_TEST_MODELS=1 to run with real models"
)


@pytest.fixture
def semantic_library(make_library, tmp_path):
    model_dir = os.environ.get("KNOWLEDGE_TEST_MODEL_DIR") or str(tmp_path / "models")

    def factory(**overrides):
        return make_library(search_mode="hybrid", model_dir=type(tmp_path)(model_dir), **overrides)

    return factory


def top_documents(library, query, limit=3):
    return [result["document"] for result in library.search(query, library.collections(), limit)]


def test_finds_a_paraphrase_that_shares_no_keywords(root, semantic_library):
    write_pdf(root / "contracts" / "lease.pdf", ["Either party may end this agreement with thirty days written notice."])
    write_pdf(root / "contracts" / "invoice.pdf", ["Payment is due within fourteen days of the invoice date."])
    write_pdf(root / "recipes" / "bread.pdf", ["Knead the dough for ten minutes and let it rise overnight."])
    library = semantic_library()
    library.sync_all()

    assert library.semantic
    assert top_documents(library, "how can I get out of the contract early?", limit=1) == ["lease.pdf"]


def test_reranker_and_title_context_answer_a_question_about_the_title(root, semantic_library):
    write_pdf(root / "papers" / "a.pdf", ["Denoising Diffusion Models", "We used a batch size of 128 for all runs."])
    write_pdf(root / "papers" / "b.pdf", ["Residual Networks for Images", "We used a batch size of 256 for all runs."])
    library = semantic_library()
    library.sync_all()

    results = library.search("batch size for the diffusion model", library.collections(), 2)

    assert (results[0]["document"], results[0]["page"]) == ("a.pdf", 2)
    assert "Denoising" not in results[0]["excerpt"]


def test_off_topic_question_is_flagged_as_a_weak_match(root, semantic_library):
    write_pdf(root / "papers" / "a.pdf", ["We trained the network with the Adam optimizer for ten epochs."])
    library = semantic_library()
    library.sync_all()

    on_topic = library.search("which optimizer was used for training", library.collections(), 3)
    off_topic = library.search("what is the boiling point of mercury", library.collections(), 3)

    assert not library.weak_match(on_topic)
    assert library.weak_match(off_topic)


def test_vectors_are_reused_after_restart(root, semantic_library, monkeypatch):
    write_pdf(root / "notes" / "a.pdf", ["Vectors should only be computed once per file."])
    semantic_library().sync_all()

    from mcp_knowledge_engine import vectors

    calls = []
    original = vectors.Embedder.passages
    monkeypatch.setattr(vectors.Embedder, "passages", lambda self, texts: calls.append(texts) or original(self, texts))
    restarted = semantic_library()
    restarted.sync_all()

    assert calls == []
    assert top_documents(restarted, "computed once", limit=1) == ["a.pdf"]


def test_unavailable_model_falls_back_to_keyword_search(root, make_library):
    write_pdf(root / "notes" / "a.pdf", ["Keyword search still works without the model."])
    library = make_library(search_mode="hybrid", embedding_model="no-such/model-name")
    library.sync_all()

    assert not library.semantic
    assert top_documents(library, "keyword search", limit=1) == ["a.pdf"]
