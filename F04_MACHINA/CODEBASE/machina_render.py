"""machina_render.py — orchestration du bras Remotion (F04).

Étapes : coupe FFmpeg selon cutlist -> rendu Remotion (muet) -> mux audio F02 -> wipe.
Aucun secret dans ce fichier : tokens via secrets Modal / GitHub Actions.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path


def load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def build_cut_cmd(cutlist: dict, src: str = "video_raw.mp4",
                  out: str = "video_assemblee.mp4") -> list[list[str]]:
    """Découpe chaque segment puis concatène dans l'ordre."""
    segs = {s["id"]: s for s in cutlist["segments"]}
    cmds = []
    for i, sid in enumerate(cutlist["order"]):
        s = segs[sid]
        cmds.append(["ffmpeg", "-y", "-ss", str(s["in_s"]), "-to", str(s["out_s"]),
                     "-i", src, "-c", "copy", f"seg_{i:03d}.mp4"])
    list_file = Path("segments.txt")
    list_file.write_text("".join(f"file 'seg_{i:03d}.mp4'\n" for i in range(len(cutlist["order"]))),
                         encoding="utf-8")
    cmds.append(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "segments.txt",
                 "-c", "copy", out])
    return cmds


def build_mux_cmd(video: str = "video_visuelle.mp4", audio: str = "audio_final.mp3",
                  out: str = "clean_final.mp4") -> list[str]:
    """Muxe l'audio déjà mixé par F02 — aucune modification du son."""
    return ["ffmpeg", "-y", "-i", video, "-i", audio,
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            "-shortest", "-map_metadata", "-1", "-movflags", "+faststart", out]


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def verify(cutlist: dict, codex: dict, audio: dict) -> list[str]:
    """Vérifications croisées avant rendu (identiques à F03_FULGUR)."""
    errors = []
    ids = {s["id"] for s in cutlist["segments"]}
    if set(cutlist["order"]) != ids:
        errors.append("cutlist.order != segments ids")
    for o in codex.get("text_overlays", []):
        if o.get("segment_id") not in ids:
            errors.append(f"texte {o.get('id')}: segment_id inconnu")
    if audio.get("song_drop_at") is None:
        errors.append("audio_map.song_drop_at absent")
    if codex.get("ending", {}).get("start_s") != audio.get("ending", {}).get("fade_from"):
        errors.append("fade_from != ending.start_s")
    return errors
