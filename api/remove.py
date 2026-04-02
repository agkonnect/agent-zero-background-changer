from helpers.api import ApiHandler, Input, Output
from flask import Request
from usr.plugins.background_changer.helpers.config import load_config, save_config, BG_DIR


class Remove(ApiHandler):
    @classmethod
    def get_methods(cls) -> list[str]:
        return ["POST"]

    async def process(self, input: Input, request: Request) -> Output:
        cfg = load_config()
        if cfg.get("filename"):
            old_file = BG_DIR / cfg["filename"]
            if old_file.exists():
                old_file.unlink()
        cfg["filename"] = None
        cfg["enabled"] = False
        save_config(cfg)
        return {"success": True}
