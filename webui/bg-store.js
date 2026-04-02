import { createStore } from "/js/AlpineStore.js";
import { toastFrontendError, toastFrontendSuccess } from "/components/notifications/notification-store.js";

const PLUGIN = "Background Changer";

export const store = createStore("bgChangerStore", {
    // State
    enabled: false,
    url: null,
    opacity: 0.15,
    blur: 0,
    size: "cover",
    loading: false,
    uploading: false,
    dragOver: false,
    previewUrl: null,

    async init() {
        await this.loadInfo();
    },

    async onOpen() {
        await this.loadInfo();
    },

    cleanup() {},

    async loadInfo() {
        try {
            const res = await fetch("/api/plugins/background_changer/info");
            if (!res.ok) throw new Error("Failed to load background info");
            const data = await res.json();
            this.enabled = data.enabled ?? false;
            this.url = data.url ?? null;
            this.opacity = data.opacity ?? 0.15;
            this.blur = data.blur ?? 0;
            this.size = data.size ?? "cover";
            this.previewUrl = this.url;
        } catch (e) {
            toastFrontendError("Failed to load background settings", PLUGIN);
        }
    },

    async uploadFile(file) {
        if (!file) return;
        const allowed = ["image/png", "image/jpeg", "image/gif", "image/webp", "image/avif", "image/bmp"];
        if (!allowed.includes(file.type)) {
            toastFrontendError("Unsupported file type. Use PNG, JPG, GIF, WEBP, AVIF or BMP.", PLUGIN);
            return;
        }
        this.uploading = true;
        try {
            const form = new FormData();
            form.append("image", file);
            const res = await fetch("/api/plugins/background_changer/upload", {
                method: "POST",
                body: form,
            });
            const data = await res.json();
            if (data.error) throw new Error(data.error);
            this.url = data.url;
            this.previewUrl = data.url + "?t=" + Date.now();
            this.enabled = true;
            window.dispatchEvent(new CustomEvent("background-changer:update"));
            toastFrontendSuccess("Background image updated!", PLUGIN);
        } catch (e) {
            toastFrontendError(e.message || "Upload failed", PLUGIN);
        } finally {
            this.uploading = false;
        }
    },

    handleDrop(event) {
        this.dragOver = false;
        const file = event.dataTransfer?.files?.[0];
        if (file) this.uploadFile(file);
    },

    handleFileInput(event) {
        const file = event.target?.files?.[0];
        if (file) this.uploadFile(file);
    },

    async saveSettings() {
        try {
            const res = await fetch("/api/plugins/background_changer/update_settings", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    opacity: this.opacity,
                    blur: this.blur,
                    enabled: this.enabled,
                    size: this.size,
                }),
            });
            const data = await res.json();
            if (!data.success) throw new Error("Failed to save settings");
            window.dispatchEvent(new CustomEvent("background-changer:update"));
        } catch (e) {
            toastFrontendError("Failed to save settings", PLUGIN);
        }
    },

    async removeBackground() {
        try {
            const res = await fetch("/api/plugins/background_changer/remove", { method: "POST" });
            const data = await res.json();
            if (!data.success) throw new Error("Failed to remove");
            this.url = null;
            this.previewUrl = null;
            this.enabled = false;
            window.dispatchEvent(new CustomEvent("background-changer:update"));
            toastFrontendSuccess("Background removed", PLUGIN);
        } catch (e) {
            toastFrontendError("Failed to remove background", PLUGIN);
        }
    },

    get opacityPercent() {
        return Math.round(this.opacity * 100);
    },
});
