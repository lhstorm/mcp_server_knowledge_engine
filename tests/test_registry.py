import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REGISTRY = REPO / "registry" / "knowledge-engine"


def load_generator():
    spec = importlib.util.spec_from_file_location("generate_tools_json", REPO / "scripts" / "generate_tools_json.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_registry_tools_json_matches_the_server():
    expected = load_generator().render()

    assert (REGISTRY / "tools.json").read_text(encoding="utf-8") == expected, (
        "registry/knowledge-engine/tools.json is out of date; run: python scripts/generate_tools_json.py"
    )


def test_registry_server_yaml_matches_the_image_layout():
    server_yaml = (REGISTRY / "server.yaml").read_text(encoding="utf-8")
    dockerfile = (REPO / "Dockerfile").read_text(encoding="utf-8")

    assert '"{{knowledge-engine.root}}:/knowledge:ro"' in server_yaml
    assert ":/cache" in server_yaml
    assert "KNOWLEDGE_ROOT=/knowledge" in dockerfile
    assert "KNOWLEDGE_CACHE_DIR=/cache" in dockerfile
