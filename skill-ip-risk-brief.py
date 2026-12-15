#!/usr/bin/env python3
"""IP 위험도 브리프 스킬 — IP 의 국가·ASN·VPN/중계접속 여부와 같은 IP 를 쓰는 도메인 수를 묶어 위험도를 요약합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
