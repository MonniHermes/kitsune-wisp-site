"""Garde-fous du site statique : pages obligatoires, liens internes, aucune dépendance tierce."""
import re
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = sorted(SITE.rglob("*.html"))
REF = re.compile(r'(?:src|href)="(/[^"#?]*)')


def resolve(path: str) -> Path:
    target = SITE / path.lstrip("/")
    return target / "index.html" if path.endswith("/") or target.is_dir() else target


def test_required_pages_exist():
    # Google OAuth publication needs a home page and a privacy policy on the domain.
    for page in ["index.html", "en/index.html", "confidentialite.html", "en/privacy.html", "mentions-legales.html", "404.html"]:
        assert (SITE / page).is_file(), page
    assert (SITE / "CNAME").read_text().strip() == "kitsunewisp.com"


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(SITE)))
def test_internal_links_resolve(page):
    missing = [ref for ref in REF.findall(page.read_text()) if not resolve(ref).exists()]
    assert missing == []


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(SITE)))
def test_no_third_party_assets(page):
    # The privacy policy promises no cookies, analytics or third-party requests.
    html = page.read_text()
    assert re.findall(r'\b(?:src|srcset)="https?://', html) == []
    assert re.findall(r'<link rel="(?:stylesheet|icon|preload|apple-touch-icon)"[^>]*href="https?://', html) == []
    assert "<script" not in html


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(SITE)))
def test_page_basics(page):
    html = page.read_text()
    assert re.search(r'<html lang="(fr|en)">', html)
    assert "<title>" in html and 'name="viewport"' in html
    assert re.findall(r"<img(?![^>]*alt=)[^>]*>", html) == []


def test_privacy_policy_covers_youtube_api():
    for page in ["confidentialite.html", "en/privacy.html"]:
        html = (SITE / page).read_text()
        assert "YouTube API Services" in html or "services d'API YouTube" in html
        assert "security.google.com/settings/security/permissions" in html
