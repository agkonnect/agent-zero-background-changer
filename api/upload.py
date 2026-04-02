from pathlib import Path
from helpers.api import ApiHandler, Input, Output
from flask import Request
from usr.plugins.background_changer.helpers.config import (
    load_config, save_config, get_bg_url,
    BG_DIR, ALLOWED_EXTENSIONS
)


class Upload(ApiHandler):
    @classmethod
    def get_methods(cls) -> list[str]:
        return ["POST"]

    async def process(self, input: Input, request: Request) -> Output:
        if "image" not in request.files:
            return {"error": "No image file provided"}

        file = request.files["image"]
        if not file.filename:
            return {"error": "Empty filename"}

        ext = Path(file.filename).suffix.lower()
        if ext not in ALLOWED_EXTENSIONS:
            return {"error": f"File type '{ext}' not allowed. Use: {', '.join(ALLOWED_EXTENSIONS)}"}

        BG_DIR.mkdir(parents=True, exist_ok=True)

        cfg = load_config()
        # Remove old background file
        if cfg.get("filename"):
            old_file = BG_DIR / cfg["filename"]
            if old_file.exists():
                old_file.unlink()

        filename = f"current_bg{ext}"
        dest = BG_DIR / filename
        file.save(str(dest))

        cfg["filename"] = filename
        cfg["enabled"] = True
        save_config(cfg)

        return {
            "success": True,
            "url": get_bg_url(cfg),
            "filename": filename,
        }
