import base64
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def test_banner():
    banner = ET.parse(ROOT / "assets/banner.svg").getroot()
    image = banner.find("{http://www.w3.org/2000/svg}image")
    data = image.attrib["{http://www.w3.org/1999/xlink}href"]
    assert data.startswith("data:image/png;base64,")
    assert base64.b64decode(data.split(",")[1]) == (ROOT / "assets/logo.png").read_bytes()


def test_profile():
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    profile = (ROOT / "profile/README.md").read_text(encoding="utf8")
    base = "https://raw.githubusercontent.com/Danton-org/.github/main/"
    assert profile == readme.replace("(assets/banner.svg)", f"({base}assets/banner.svg)")
    assert profile.startswith("![DietIA")
    for term in ("assets/banner.svg", "Chiqo", "Danton-org/DietIA", "Danton-org/mendel"):
        assert term in profile
