# tests/test_hash_stability.py
from pathlib import Path

from extraction.hashing import sha256_file_bytes


def test_sha256_file_bytes_is_stable(tmp_path: Path) -> None:
    """
    Writing the same logical content in different ways
    must produce the same SHA256, because we hash the raw bytes on disk.
    """
    content = "hash-stability-test"

    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    # Write the same bytes explicitly to both files.
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    # Write same logical content in two different ways.
    file1.write_text(content, encoding="utf-8")
    file2.write_bytes(content.encode("utf-8"))


    hash1 = sha256_file_bytes(file1)
    hash2 = sha256_file_bytes(file2)

    assert hash1 == hash2
