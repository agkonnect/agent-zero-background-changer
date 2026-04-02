from helpers.api import ApiHandler, Input, Output
from flask import Request, jsonify
from usr.plugins.background_changer.helpers.config import load_config, get_bg_url


class Info(ApiHandler):
    @classmethod
    def get_methods(cls) -> list[str]:
        return ["GET"]

    @classmethod
    def requires_auth(cls) -> bool:
        return False

    async def process(self, input: Input, request: Request) -> Output:
        cfg = load_config()
        return {
            "enabled": cfg["enabled"],
            "url": get_bg_url(cfg),
            "opacity": cfg["opacity"],
            "blur": cfg["blur"],
            "size": cfg.get("size", "cover"),
            "position": cfg.get("position", "center center"),
        }
