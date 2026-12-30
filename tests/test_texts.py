"""
Every text exists in English AND Italian, and every guide entry is complete. A missing text crashes the app
in front of a client (KeyError), so these checks look at the files directly, without running the app.
"""
import re
import string

from conftest import ROOT
import i18n
from guide import BOOKS, GUIDE


def placeholders(text):
    """The {names} a text expects, e.g. 'Found {n} points' -> {'n'}."""
    return {name for _, name, _, _ in string.Formatter().parse(text) if name}


def test_every_text_in_both_languages():
    for key, pair in i18n._T.items():
        assert isinstance(pair, tuple) and len(pair) == 2, key
        en, it = pair
        assert en.strip() and it.strip(), f"{key}: empty text"


def test_same_placeholders_in_both_languages():
    """If English says {n} and Italian forgets it (or misspells it), the Italian screen crashes."""
    for key, (en, it) in i18n._T.items():
        assert placeholders(en) == placeholders(it), key


def test_long_texts_in_both_languages():
    for name in ("HELP", "METHOD"):
        texts = getattr(i18n, name)
        assert set(texts) == {"en", "it"} and all(v.strip() for v in texts.values()), name


def test_every_text_used_in_the_code_exists():
    """t("some_key") in app.py or report.py must point to a real text (a typo would crash that screen)."""
    for file in ("app.py", "report.py"):
        code = (ROOT / file).read_text(encoding="utf-8")
        # whole keys only: t('g_' + part) builds its key at run time and can't be checked here
        for key in re.findall(r"""\bt\(\s*["']([a-z0-9_]+)["']\s*[,)]""", code):
            assert key in i18n.TEXTS, f"{file}: t('{key}') has no text in i18n.py"


def test_every_guide_entry_complete():
    for key, e in GUIDE.items():
        assert key.startswith("g_"), key
        assert e["kind"] in ("in_tool", "theory_only"), key
        needed = ["title", "tldr", "deep"] + (["what", "how", "why"] if e["kind"] == "in_tool" else ["why_not"])
        for field in needed:
            pair = e.get(field)
            assert isinstance(pair, tuple) and len(pair) == 2 and all(x.strip() for x in pair), f"{key}.{field}"
        assert e["sources"], f"{key}: no source"
        for s in e["sources"]:
            assert s["book"] in BOOKS and s["status"] in ("green", "yellow", "red"), (key, s)
            assert len(s["where"]) == 2 and all(x.strip() for x in s["where"]), (key, s)
            if s["status"] == "green":  # checked against the book: must say when, and link the online book (FPP)
                assert s.get("checked"), (key, s)
                assert s.get("url") or s["book"] in ("DFBP", "MMTSF"), (key, s)  # private copies have no link


def test_every_guide_button_has_an_entry():
    code = (ROOT / "app.py").read_text(encoding="utf-8")
    for key in re.findall(r"""guide_button\(\s*["']([a-z0-9_]+)["']""", code):
        assert key in GUIDE, f"app.py: guide_button('{key}') has no entry in guide.py"


def test_walk_through_covers_every_entry_once():
    """Decision 107: the Guide tab's tour visits every guide entry exactly once, at a real place in the app."""
    from guide import WALK
    keys = [k for _, k in WALK]
    assert sorted(keys) == sorted(GUIDE), set(GUIDE) ^ set(keys)
    assert len(keys) == len(set(keys))
    for place, _ in WALK:
        assert place in i18n.TEXTS, place


def test_every_guide_entry_has_a_button_or_is_in_the_tour():
    """Handoff section 8: every entry can be opened from the screen (a 📖 button), not only from the tour."""
    code = (ROOT / "app.py").read_text(encoding="utf-8")
    buttons = set(re.findall(r"""guide_button\(\s*["']([a-z0-9_]+)["']""", code))
    assert buttons == set(GUIDE), set(GUIDE) ^ buttons


def test_every_inventory_item_has_a_guide_entry():
    """Handoff section 8, check 1: every screen element listed in the Phase 0 inventory is explained by an entry."""
    from guide import COVERS
    inventory = (ROOT / "docs" / "phase0-inventory.md").read_text(encoding="utf-8")
    items = set(re.findall(r"^\| \d+ \|.*?`(g_[a-z0-9_]+)`", inventory, flags=re.M))
    assert len(items) >= 70, len(items)  # the inventory table was read
    missing = sorted(i for i in items if COVERS.get(i) not in GUIDE and i not in GUIDE)
    assert not missing, missing
