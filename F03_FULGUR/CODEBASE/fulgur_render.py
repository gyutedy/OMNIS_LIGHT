"""fulgur_render.py — référence technique du rendu Gemini (OpenCV + Pillow + FFmpeg).

Le skill f03-fulgur-gemini applique ces principes directement dans l'ordinateur Gemini.
Ce fichier n'est pas exécuté par un runner externe : il documente la logique.
"""
from __future__ import annotations

import json
from pathlib import Path


def load_contracts(indir: str) -> dict:
    """Charge les 4 JSON + audio_map depuis IN/."""
    out = {}
    for name in ("cutlist", "recit", "codex", "metadata", "audio_map"):
        p = Path(indir) / f"{name}.json"
        if p.is_file():
            out[name] = json.loads(p.read_text(encoding="utf-8"))
    return out


def absolute_frame(segment_id: str, offset_s: float, cutlist: dict, fps: int) -> int:
    """Convertit une ancre (segment_id + offset) en frame de la vidéo assemblée."""
    order = cutlist["order"]
    segments = {s["id"]: s for s in cutlist["segments"]}
    before = 0.0
    for sid in order:
        if sid == segment_id:
            break
        s = segments[sid]
        before += s["out_s"] - s["in_s"]
    return int(round((before + offset_s) * fps))


def ending_action(codex: dict, frame: int, fps: int, total_frames: int) -> str | None:
    """Retourne l'action de fin pour la frame courante."""
    end = codex.get("ending", {})
    start = int(round(float(end.get("start_s", 0)) * fps))
    if frame < start:
        return None
    mode = end.get("mode")
    if mode == "fade_out":
        return "fade"
    if mode == "freeze":
        return "freeze"
    if mode == "loop_hook":
        return "loop_seam" if frame >= total_frames - 3 else None
    return None


def verify_contracts(c: dict) -> list[str]:
    """Vérifications croisées avant rendu. Retourne la liste des erreurs."""
    errors = []
    codex, cutlist = c.get("codex"), c.get("cutlist")
    audio = c.get("audio_map")
    if not codex or not cutlist:
        return ["codex.json et cutlist.json requis"]
    ids = {s["id"] for s in cutlist["segments"]}
    for o in codex.get("text_overlays", []):
        if o.get("segment_id") not in ids:
            errors.append(f"texte {o.get('id')}: segment_id inconnu")
    peak = codex.get("emotional_peak", {}).get("segment_id")
    if peak and peak not in ids:
        errors.append("emotional_peak: segment_id inconnu")
    if audio:
        if abs(float(audio.get("song_drop_at", -1)) - peak_to_seconds(codex, cutlist)) > 0.05:
            errors.append("song_drop_at != pic narratif")
        if "ending" in codex and "ending" in audio:
            if abs(codex["ending"]["start_s"] - audio["ending"]["fade_from"]) > 0.01:
                errors.append("fade_from != ending.start_s")
    return errors


def peak_to_seconds(codex: dict, cutlist: dict) -> float:
    """Convertit emotional_peak en secondes absolues (réutilisé par F02)."""
    peak = codex["emotional_peak"]
    order = cutlist["order"]
    segs = {s["id"]: s for s in cutlist["segments"]}
    before = 0.0
    for sid in order:
        if sid == peak["segment_id"]:
            break
        before += segs[sid]["out_s"] - segs[sid]["in_s"]
    return before + float(peak["offset"])


FINAL_FFMPEG = [
    "ffmpeg", "-y", "-i", "video_visuelle.mp4", "-i", "audio_final.mp3",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
    "-shortest", "-map_metadata", "-1", "-movflags", "+faststart",
    "clean_final.mp4",
]
