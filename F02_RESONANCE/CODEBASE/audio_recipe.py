"""audio_recipe.py — recettes FFmpeg de F02_RESONANCE (référence technique).

Le skill Gemini applique ces recettes directement dans le sandbox.
Ce fichier documente les commandes exactes, il n'est pas exécuté par un runner externe.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path


def slowed(src: str, dst: str, speed: float) -> list[str]:
    """Ralenti modéré : atempo accepte 0.5 à 2.0."""
    return ["ffmpeg", "-y", "-i", src, "-filter:a", f"atempo={speed}", dst]


def extreme_slowed(src: str, dst: str, speed: float, sr: int = 44100) -> list[str]:
    """Ralenti extrême (< 0.5) : asetrate + aresample, sinon atempo échoue."""
    return ["ffmpeg", "-y", "-i", src, "-filter:a",
            f"asetrate={sr}*{speed},aresample={sr}", dst]


def sped(src: str, dst: str, speed: float) -> list[str]:
    return ["ffmpeg", "-y", "-i", src, "-filter:a", f"atempo={speed}", dst]


def loop_extract(src: str, dst: str, loop_in: float, loop_out: float) -> list[str]:
    """Extrait une partie de la chanson et la boucle sur la durée voulue."""
    length = loop_out - loop_in
    return ["ffmpeg", "-y", "-ss", str(loop_in), "-to", str(loop_out), "-i", src,
            "-filter:a", f"aloop=loop=-1:size={int(44100 * length)}", "-t", str(length), dst]


def cut_sfx(src: str, dst: str, trim_in: float, trim_out: float,
            speed: float = 1.0, volume: float = 1.0) -> list[str]:
    return ["ffmpeg", "-y", "-ss", str(trim_in), "-to", str(trim_out), "-i", src,
            "-filter:a", f"atempo={speed},volume={volume}", dst]


def fade_loudnorm(src: str, dst: str, start_s: float, duration_s: float,
                  lufs: float = -14) -> list[str]:
    return ["ffmpeg", "-y", "-i", src, "-af",
            f"afade=t=out:st={start_s}:d={duration_s},"
            f"loudnorm=I={lufs}:TP=-1:LRA=11", dst]


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def load_map(path: str) -> dict:
    """Lit audio_map.json (schema omnis.audio.v1)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    assert data.get("schema_version") == "omnis.audio.v1", "mauvais schéma audio"
    return data
