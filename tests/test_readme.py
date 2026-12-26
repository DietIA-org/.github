from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_profile():
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    profile = (ROOT / "profile/README.md").read_text(encoding="utf8")
    assert profile == readme
    assert profile.startswith("# DietIA\n")
    assert "banner" not in profile.lower()
    for term in ("Chiqo", "DietIA-org/DietIA", "DietIA-org/mendel"):
        assert term in profile
