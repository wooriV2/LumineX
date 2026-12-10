# -*- coding: utf-8 -*-
r"""
남녀 키스 듀오 번들 수정본 34개로 presets/ 의 기존 파일을 같은 키로 덮어쓴다.
  la_kissmf_fix34_bundle.json -> la_kissmf_duo_NNN (34개, 키는 기존과 동일)
  - 벽 포즈(W1) 18개 + 딥 키스(W4) 12개: 다리 든 문장 -> 두 발 바닥 + 허리 잡기
  - Nubian booty builder 5개: 여성 체형을 glamour hourglass로 교체 (014, 038, 039, 043, 049)
카테고리·키 목록은 이미 등록되어 있어 presets_meta.py 패치는 필요 없다.

사용법 (PowerShell, 레포 루트에서):
  $env:PYTHONUTF8="1"
  python preset_builders\patch_la_kissmf_fix_1_json.py

사전 준비: 번들 JSON을 이 스크립트와 같은 preset_builders\ 폴더에 두세요.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLES = ["la_kissmf_fix34_bundle.json"]
PRESETS_DIR = os.path.join(HERE, "..", "presets")
CAT_PREFIX = "\U0001F3FA Living Artifact"


def main():
    total = 0
    for fn in BUNDLES:
        with open(os.path.join(HERE, fn), "r", encoding="utf-8-sig") as f:
            items = json.load(f)
        n = 0
        for item in items:
            assert item["category"].startswith(CAT_PREFIX), item["category"]
            path = os.path.join(PRESETS_DIR, f"{item['key']}.json")
            # 수정본은 이미 등록된 키만 덮어쓴다 (새 키가 생기면 중단)
            if not os.path.exists(path):
                print(f"  [중단] 기존 프리셋이 없는 키: {item['key']}")
                sys.exit(1)
            out = {"key": item["key"], "category": item["category"], "title": item["title"],
                   "prompt": item["prompt"], "meta": item["meta"]}
            with open(path, "w", encoding="utf-8") as f2:
                json.dump(out, f2, ensure_ascii=False, indent=2)
            n += 1
        total += n
        print(f"  {fn}: {n}개")
    print(f"완료: 기존 preset {total}개를 덮어썼습니다.")


if __name__ == "__main__":
    main()
