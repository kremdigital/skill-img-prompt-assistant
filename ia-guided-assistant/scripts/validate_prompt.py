#!/usr/bin/env python3
"""Emit mechanical warnings for an image prompt. No external dependencies."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MODELS = ("gpt-image-2", "nano-banana-2", "seedream-5-5")


def validate(text: str, model: str) -> list[dict[str, str]]:
    warnings: list[dict[str, str]] = []

    def add(code: str, message: str) -> None:
        warnings.append({"code": code, "message": message})

    stripped = text.strip()
    if not stripped:
        add("empty_prompt", "The prompt is empty.")
        return warnings

    words = re.findall(r"\b[\w’'-]+\b", stripped, flags=re.UNICODE)
    lower = stripped.lower()

    if re.search(r"\[(?:your|insert|subject|scene|style|artifact|exact|line|role|position|one)[^\]]{0,100}\]|<(?:your|insert)[^>]{0,100}>", stripped, re.I):
        add("placeholder", "Replace unresolved template placeholders with actual content.")

    quality_terms = re.findall(r"\b(?:8k|16k|masterpiece|stunning|ultra[- ]detailed|best quality|trending)\b", lower)
    if len(quality_terms) >= 2:
        add("quality_spam", "Replace generic quality keywords with observable light, material, composition, or texture cues.")

    if re.search(r"\b(?:model|quality|background|output_format|input_fidelity|width|height|resolution)\s*=", stripped, re.I):
        add("parameter_leak", "Move API-style parameters into a separate settings note unless their inclusion was explicitly requested.")

    if model == "seedream-5-5" and len(words) > 600:
        add("seedream_length", f"Seedream prompt has about {len(words)} words; provider guidance recommends staying under about 600 English words.")

    edit_terms = re.findall(r"\b(?:edit|change|replace|remove|recolor|swap)\b", lower)
    preserve_terms = re.search(r"\b(?:preserve|keep|unchanged|do not change anything else|change nothing else|сохран|не меня)\b", lower)
    if edit_terms and not preserve_terms:
        add("missing_preserve", "For editing, add an explicit preserve/keep list and identify the sole base image.")

    independent_changes = len(re.findall(r"\b(?:replace|remove|recolor|swap)\b", lower))
    if independent_changes >= 3 and not re.search(r"\bseparate (?:prompts|requests|rounds)\b", lower):
        add("dense_edit", "Several independent edits detected; consider one major change per round.")

    if re.search(r"(?i)(?<!GPT )(?<!GTP )\bimage [1-9]\d*\b", stripped):
        add("at_reference_labels", "Use @image1, @image2, and so on in upload order instead of bare Image 1 / image 1 labels.")

    if re.search(r"\b(?:exact text|verbatim|точный текст|дословно)\b", lower) and not re.search(r"[\"“”«»]", stripped):
        add("unquoted_exact_text", "Quote each required on-image string and preserve its order, case, and punctuation.")

    if "@image1" in lower and "@image2" in lower and not re.search(r"\b(?:only|role|supplies|ignore|sole base)\b", lower):
        add("reference_roles", "Assign narrow roles to multiple references and state what each should ignore.")

    if re.search(r"\b(?:transparent|rgba|прозрач)\b", lower):
        if not re.search(r"\b(?:alpha|png|webp|cutout)\b", lower):
            add("alpha_verification", "Distinguish the transparency request from export settings; verify PNG/WebP alpha or use a cutout fallback.")
        if "checkerboard" not in lower:
            add("checkerboard_check", "For transparent assets, exclude a drawn checkerboard and inspect the actual alpha channel.")

    if model == "nano-banana-2":
        negatives = len(re.findall(r"\bno\s+", lower))
        if negatives >= 5:
            add("positive_framing", "Nano Banana guidance favors positive desired states over a long list of negations where practical.")
        if re.search(r"\b(?:current|today|latest|real-time)\b", lower) and not re.search(r"\b(?:search|ground|find|verify)\b", lower):
            add("grounding_route", "For current real-world content, use search + analysis + visual translation only when grounding is enabled.")

    if model == "gpt-image-2" and re.search(r"\b(?:complexity|markup|output_format\s*=\s*[\"'](?:svg|gif))", lower):
        add("newer_version_leak", "Do not assign newer GPT Image 2.5/2.6 features to GPT Image 2 without verification.")

    if model == "seedream-5-5" and re.search(r"\b4k\b", lower):
        add("seedream_4k", "Do not assume a 4K tier for Seedream 5.5; verify the selected provider's size contract.")

    return warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt_file", type=Path, help="UTF-8 text file containing the prompt")
    parser.add_argument("--model", choices=MODELS, required=True)
    parser.add_argument("--json", action="store_true", help="Print machine-readable warnings")
    args = parser.parse_args()

    try:
        text = args.prompt_file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"Unable to read prompt: {exc}", file=sys.stderr)
        return 2

    warnings = validate(text, args.model)
    if args.json:
        print(json.dumps({"model": args.model, "warnings": warnings}, ensure_ascii=False, indent=2))
    else:
        for warning in warnings:
            print(f"WARNING {warning['code']}: {warning['message']}")
        print(f"{len(warnings)} warning(s) for {args.model}. Mechanical checks only; review meaning and provider documentation.")

    return 2 if any(item["code"] == "empty_prompt" for item in warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
