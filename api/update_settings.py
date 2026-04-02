import re
from helpers.api import ApiHandler, Input, Output
from flask import Request
from usr.plugins.background_changer.helpers.config import load_config, save_config


class UpdateSettings(ApiHandler):
    @classmethod
    def get_methods(cls) -> list[str]:
        return ["POST"]

    async def process(self, input: Input, request: Request) -> Output:
        cfg = load_config()

        if "opacity" in input:
            cfg["opacity"] = max(0.0, min(1.0, float(input["opacity"])))
        if "blur" in input:
            cfg["blur"] = max(0, min(20, int(input["blur"])))
        if "enabled" in input:
            cfg["enabled"] = bool(input["enabled"])
        if "size" in input and input["size"] in ("cover", "contain", "auto"):
            cfg["size"] = input["size"]
        if "position" in input:
            # Whitelist safe CSS background-position values (keywords, %, px only)
            pos = str(input["position"]).strip()
            if re.fullmatch(r'[a-z]+( [a-z]+)?|\d+(px|%)( \d+(px|%))?|(top|center|bottom)(\s(left|center|right))?', pos):
                cfg["position"] = pos

        save_config(cfg)
        return {"success": True, "config": cfg}
