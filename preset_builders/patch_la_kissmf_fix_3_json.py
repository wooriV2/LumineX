# -*- coding: utf-8 -*-
r"""
남녀 키스 듀오 번들 3차 수정본 28개로 presets/ 의 기존 파일을 같은 키로 덮어쓴다.
(patch_la_kissmf_fix_1_json.py, patch_la_kissmf_fix_2_json.py 를 먼저 실행한 상태에서 실행)
  la_kissmf_fix3_bundle.json -> la_kissmf_duo_NNN (28개, 키는 기존과 동일)
  - F11(18개): 남성은 앉을 자리(분수대 턱/계단/등받이 없는 벤치)에 앉고, 여성은 옆에 서서 허리를 숙여 키스
               제목: 마주 보고 무릎 위에 앉아 키스 -> 앉은 남성에게 서서 허리 숙여 키스
  - F15(10개): 앉을 자리에 앉고 남성의 남는 손을 자리 위에 놓아 남성 중앙이 보이게
카테고리·키 목록은 이미 등록되어 있어 presets_meta.py 패치는 필요 없다.

사용법 (PowerShell, 레포 루트에서):
  $env:PYTHONUTF8="1"
  python preset_builders\patch_la_kissmf_fix_3_json.py

사전 준비: 번들 JSON을 이 스크립트와 같은 preset_builders\ 폴더에 두세요.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLES = ["la_kissmf_fix3_bundle.json"]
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
