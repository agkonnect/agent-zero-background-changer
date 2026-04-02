import json
from pathlib import Path

PLUGIN_DIR = Path(__file__).parent.parent
BG_DIR = PLUGIN_DIR / "webui" / "bg"
CONFIG_FILE = PLUGIN_DIR / "bg_config.json"

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".bmp"}

DEFAULT_CONFIG = {
    "enabled": True,
    "filename": None,
    "opacity": 0.15,
    "blur": 0,
    "size": "cover",
    "position": "center center",
}


def load_config() -> dict:
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE) as f:
                cfg = json.load(f)
                return {**DEFAULT_CONFIG, **cfg}
        except Exception:
            pass
    return dict(DEFAULT_CONFIG)


def save_config(cfg: dict) -> None:
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(cfg, f, indent=2)


def get_bg_url(cfg: dict) -> str | None:
    filename = cfg.get("filename")
    if filename and (BG_DIR / filename).exists():
        return f"/plugins/background_changer/webui/bg/{filename}"
    return None
