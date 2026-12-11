"""SeedNation tracker tests."""

import asyncio

import pytest

from src.meta import Meta
from src.trackers.UNIT3D.seednation import SeedNation
from src.trackersetup import tracker_class_map


def tracker(**options) -> SeedNation:
    return SeedNation({"DEFAULT": {}, "TRACKERS": {"SEEDNATION": options}})


def test_registered_under_its_full_name_and_sdn_alias():
    assert tracker_class_map["SEEDNATION"] is SeedNation  # noqa: S101
    assert SeedNation.display_name == "SeedNation"  # noqa: S101
    assert Meta().canonical_tracker_name("sdn") == "SEEDNATION"  # noqa: S101


def test_points_at_the_site_api():
    assert SeedNation.upload_url == "https://seednation.xyz/api/torrents/upload"  # noqa: S101
    assert SeedNation.search_url == "https://seednation.xyz/api/torrents/filter"  # noqa: S101
    assert "seednation.xyz" in SeedNation.tracker_urls  # noqa: S101


@pytest.mark.parametrize(("category", "expected"), [("MOVIE", "1"), ("TV", "2")])
def test_category_ids_match_the_upload_form(category, expected):
    result = asyncio.run(tracker().get_category_id(Meta(category=category)))
    assert result == {"category_id": expected}  # noqa: S101


@pytest.mark.parametrize(
    ("release_type", "expected"),
    [("DISC", "1"), ("REMUX", "2"), ("ENCODE", "3"), ("WEBDL", "4"), ("WEBRIP", "5"), ("HDTV", "6")],
)
def test_type_ids_match_the_upload_form(release_type, expected):
    result = asyncio.run(tracker().get_type_id(Meta(type=release_type)))
    assert result == {"type_id": expected}  # noqa: S101


@pytest.mark.parametrize(
    ("resolution", "expected"),
    [("4320p", "1"), ("2160p", "2"), ("1080p", "3"), ("1080i", "4"), ("720p", "5"), ("576p", "6"), ("576i", "7"), ("480p", "8"), ("480i", "9"), ("OTHER", "10")],
)
def test_resolution_ids_match_the_upload_form(resolution, expected):
    result = asyncio.run(tracker().get_resolution_id(Meta(resolution=resolution)))
    assert result == {"resolution_id": expected}  # noqa: S101
