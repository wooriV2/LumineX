# -*- coding: utf-8 -*-
r"""
남녀 키스 듀오 번들 4차 수정본 24개로 presets/ 의 기존 파일을 같은 키로 덮어쓴다.
(patch_la_kissmf_fix_1_json.py, fix_2, fix_3 을 먼저 실행한 상태에서 실행)
  la_kissmf_fix4_bundle.json -> la_kissmf_duo_NNN (24개, 키는 기존과 동일)
  - 앉는 포즈 W2(벤치 무릎 위, 14개)와 F15(뒤에서 안기, 10개)를 서는 포즈 3종으로 교체
    N1 서서 뒤에서 허리 감싸 안고 어깨 너머 키스 (8개)
    N2 서서 댄스 홀드로 안고 키스 (8개)
    N3 나란히 서서 고개를 돌려 키스 (8개)
  - 바뀌는 곳: 첫 문장, 두 사람의 포즈 문장, 포즈 이름(제목·meta), F15의 앉을 자리 문구
카테고리·키 목록은 이미 등록되어 있어 presets_meta.py 패치는 필요 없다.

사용법 (PowerShell, 레포 루트에서):
  $env:PYTHONUTF8="1"
  python preset_builders\patch_la_kissmf_fix_4_json.py

사전 준비: 번들 JSON을 이 스크립트와 같은 preset_builders\ 폴더에 두세요.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLES = ["la_kissmf_fix4_bundle.json"]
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
