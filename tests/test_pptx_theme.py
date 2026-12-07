import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(
    0,
    str(
        Path(__file__).parents[1]
        / ".github"
        / "skills"
        / "xlsx"
        / "scripts"
        / "office"
    ),
)

theme = import_module("helpers.pptx_theme")

THEME = b"<a:theme xmlns:a='http://schemas.openxmlformats.org/drawingml/2006/main'/>"
RELATIONSHIP = (
    b"<Relationships xmlns='http://schemas.openxmlformats.org/package/2006/relationships'>"
    b'<Relationship Type="http://schemas.openxmlformats.org/officeDocument/2006/'
    b'relationships/theme" Target="../theme/theme1.xml" Id="rId1"/>'
    b"</Relationships>"
)
PREFIXED_RELATIONSHIP = (
    "<r:Relationships xmlns:r='http://schemas.openxmlformats.org/package/2006/relationships'>"
    "<r:Relationship Type='http://schemas.openxmlformats.org/officeDocument/2006/"
    "relationships/theme' Target='../theme/theme1.xml' Id='rId1'/>"
    "</r:Relationships>"
).encode()


def _shared_master_files(notes_master: bool = False, prefixed_relationship: bool = False) -> dict[str, bytes]:
    second_master = "ppt/notesMasters/notesMaster1.xml" if notes_master else "ppt/slideMasters/slideMaster2.xml"
    relationship = PREFIXED_RELATIONSHIP if prefixed_relationship else RELATIONSHIP
    return {
        "ppt/slideMasters/slideMaster1.xml": b"",
        "ppt/slideMasters/_rels/slideMaster1.xml.rels": relationship,
        second_master: b"",
        "ppt/notesMasters/_rels/notesMaster1.xml.rels"
        if notes_master
        else "ppt/slideMasters/_rels/slideMaster2.xml.rels": relationship,
        "ppt/theme/theme1.xml": THEME,
    }


def test_shared_theme_detection_parses_namespaced_relationships_and_single_quotes():
    assert theme.find_shared_master_themes(_shared_master_files(prefixed_relationship=True)) == [
        "ppt/slideMasters/slideMaster2.xml shares ppt/theme/theme1.xml with "
        "ppt/slideMasters/slideMaster1.xml"
    ]


def test_inert_notes_master_check_uses_namespace_and_element_order_not_prefix():
    files = _shared_master_files(notes_master=True)
    files["ppt/presentation.xml"] = (
        "<q:presentation xmlns:q='http://schemas.openxmlformats.org/presentationml/2006/main'>"
        "<q:sldIdLst/><q:notesMasterIdLst/></q:presentation>"
    ).encode()

    assert theme.live_shared_master_themes(files) == []


def test_notes_master_theme_is_not_inert_when_element_order_is_different():
    files = _shared_master_files(notes_master=True)
    files["ppt/presentation.xml"] = (
        "<q:presentation xmlns:q='http://schemas.openxmlformats.org/presentationml/2006/main'>"
        "<q:notesMasterIdLst/><q:sldIdLst/></q:presentation>"
    ).encode()

    assert len(theme.live_shared_master_themes(files)) == 1
