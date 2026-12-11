# Upload Assistant © 2025 Audionut & wastaken7 — Licensed under UAPL v1.0
from typing import Any

from src.trackers.common import Common
from src.trackers.UNIT3D import UNIT3D


class SeedNation(UNIT3D):
    """SeedNation (SDN) is a UNIT3D tracker for movies and TV.

    Its upload form uses the UNIT3D default IDs (Movies 1, TV 2; Full Disc 1,
    Remux 2, Encode 3, WEB-DL 4, WEBRip 5, HDTV 6; 4320p 1 through 480i 9,
    Other 10), so the base class mappings apply unchanged.
    """

    tracker = "SEEDNATION"
    display_name = "SeedNation"
    base_url = "https://seednation.xyz"
    banned_groups: tuple[str, ...] = ()
    id_url = f"{base_url}/api/torrents/"
    upload_url = f"{base_url}/api/torrents/upload"
    requests_url = f"{base_url}/api/requests/filter"
    search_url = f"{base_url}/api/torrents/filter"
    torrent_url = f"{base_url}/torrents/"
    supported_categories = ("MOVIE", "TV")
    tracker_urls = ("seednation.xyz",)

    def __init__(self, config: dict[str, Any]) -> None:
        super().__init__(config, tracker_name=self.tracker)
        self.common = Common(config)
