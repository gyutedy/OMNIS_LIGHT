"""master_commands.py — table des commandes du bot OMNIS_LIGHT.

Adapté de MURUS/F00 : seules les commandes et les noms de secrets changent.
Aucun secret en clair ici : tout vient des secrets Modal / GitHub Actions.
"""
from __future__ import annotations

FRIGATES = {
    "F01": "F01_CERVEAU — analyse, coupe, 4 JSON",
    "F02": "F02_RESONANCE — mix audio + audio_map",
    "F03": "F03_FULGUR — rendu dans l'ordinateur Gemini",
    "F04": "F04_MACHINA — rendu Remotion (Modal + GH Actions)",
}

COMMANDS = {
    "/start": "Présentation du projet OMNIS_LIGHT",
    "/aide": "Liste des commandes",
    "/run": "Lancer une frégate : /run F01|F02|F03|F04",
    "/gate": "Afficher les 4 JSON à valider",
    "/oui": "Valider le gate et autoriser la suite",
    "/non": "Rejeter le gate",
    "/statut": "État des 4 frégates",
    "/budget": "Dépenses du jour",
    "/seuil": "Fixer le seuil d'alerte : /seuil N",
    "/deploy": "Déployer via GitHub Actions → Modal",
}

GATE_AFTER = "F01"   # gate humain obligatoire entre le cerveau et l'audio
ENGINES = ("gemini", "remotion")


def parse_run(text: str) -> str | None:
    """Extrait le code frégate d'une commande /run F0X."""
    parts = text.strip().split()
    if len(parts) != 2 or parts[0].lower() != "/run":
        return None
    key = parts[1].upper()
    return key if key in FRIGATES else None


def needs_gate(key: str) -> bool:
    """Vrai si lancer cette frégate exige d'abord le gate humain."""
    return key != "F01" and GATE_AFTER == "F01"


def help_text() -> str:
    lines = ["*OMNIS_LIGHT — Veilleur*", ""]
    for cmd, desc in COMMANDS.items():
        lines.append(f"{cmd} — {desc}")
    lines.append("")
    lines.append("Frégates :")
    for key, desc in FRIGATES.items():
        lines.append(f"  {key} — {desc}")
    return "\n".join(lines)
