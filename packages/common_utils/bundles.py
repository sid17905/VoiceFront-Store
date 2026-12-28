"""Immutable HTML artifacts shared by layout, QA, and publishing.

Directories (env-overridable so every service can point at the same volume):

- generated: ``LAYOUT_BUNDLE_DIR`` (default ``.voicefront/bundles/generated``)
- repaired:  ``QA_REPAIRED_BUNDLE_DIR`` (default ``.voicefront/bundles/repaired``)
- seed:      ``data/seed/rendered_bundles`` (read-only fixtures)

``store_bundle`` allocates a fresh UUIDv4 filename and never overwrites an
existing artifact. Layout emits that id in ``X-Storefront-Version``; QA emits a
separate repaired id when a re-audited repair is stored. ``load_bundle``
resolves generated, then repaired, then seed, so a caller-supplied id present
in both generated and repaired resolves to the generated artifact (layout ids
are unique UUIDs, so this only affects manually colliding ids).
"""

import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from uuid import uuid4

from common_utils.validators import safe_child, safe_version_id

VERSION_HEADER = "X-Storefront-Version"
REPO = Path(__file__).resolve().parents[2]
SEED_BUNDLES = REPO / "data" / "seed" / "rendered_bundles"
DEFAULT_BUNDLES = REPO / ".voicefront" / "bundles"


def _bundle_dir(namespace: str) -> Path:
    setting = "QA_REPAIRED_BUNDLE_DIR" if namespace == "repaired" else "LAYOUT_BUNDLE_DIR"
    return Path(os.getenv(setting, str(DEFAULT_BUNDLES / namespace)))


def store_bundle(html: str, *, repaired: bool = False) -> str:
    directory = _bundle_dir("repaired" if repaired else "generated")
    directory.mkdir(parents=True, exist_ok=True)
    version = str(uuid4())
    with NamedTemporaryFile(dir=directory, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(html.encode("utf-8"))
        except Exception:
            handle.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(directory / f"{version}.html")
    finally:
        temporary.unlink(missing_ok=True)
    return version


def load_bundle(version_id: str) -> str:
    filename = f"{safe_version_id(version_id)}.html"
    for directory in (_bundle_dir("generated"), _bundle_dir("repaired"), SEED_BUNDLES):
        try:
            # read_text translates newlines on Windows. Preserve the original bytes.
            return safe_child(directory, filename).read_bytes().decode("utf-8")
        except FileNotFoundError:
            continue
    raise FileNotFoundError(version_id)
