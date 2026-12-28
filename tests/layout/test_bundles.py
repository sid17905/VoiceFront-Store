import uuid

import pytest

from common_utils.bundles import load_bundle, store_bundle


def test_store_bundle_allocates_fresh_uuid_and_never_overwrites(monkeypatch, tmp_path):
    generated = tmp_path / "generated"
    monkeypatch.setenv("LAYOUT_BUNDLE_DIR", str(generated))

    first = store_bundle("<html>first</html>")
    second = store_bundle("<html>second</html>")

    uuid.UUID(first)
    uuid.UUID(second)
    assert first != second
    assert (generated / f"{first}.html").read_bytes() == b"<html>first</html>"
    assert (generated / f"{second}.html").read_bytes() == b"<html>second</html>"


def test_repaired_bundle_is_stored_separately_and_resolved_by_version(monkeypatch, tmp_path):
    generated = tmp_path / "generated"
    repaired = tmp_path / "repaired"
    monkeypatch.setenv("LAYOUT_BUNDLE_DIR", str(generated))
    monkeypatch.setenv("QA_REPAIRED_BUNDLE_DIR", str(repaired))

    original = store_bundle("<html>original</html>")
    fixed = store_bundle("<html>fixed</html>", repaired=True)

    assert (generated / f"{original}.html").read_bytes() == b"<html>original</html>"
    assert (repaired / f"{fixed}.html").read_bytes() == b"<html>fixed</html>"
    assert load_bundle(original) == "<html>original</html>"
    assert load_bundle(fixed) == "<html>fixed</html>"


def test_generated_bundle_takes_precedence_when_manual_ids_collide(monkeypatch, tmp_path):
    generated = tmp_path / "generated"
    repaired = tmp_path / "repaired"
    generated.mkdir()
    repaired.mkdir()
    monkeypatch.setenv("LAYOUT_BUNDLE_DIR", str(generated))
    monkeypatch.setenv("QA_REPAIRED_BUNDLE_DIR", str(repaired))
    (generated / "shared.html").write_bytes(b"<html>generated</html>")
    (repaired / "shared.html").write_bytes(b"<html>repaired</html>")

    assert load_bundle("shared") == "<html>generated</html>"


def test_load_bundle_rejects_traversal(monkeypatch, tmp_path):
    monkeypatch.setenv("LAYOUT_BUNDLE_DIR", str(tmp_path / "generated"))
    with pytest.raises(ValueError):
        load_bundle("../escape")
