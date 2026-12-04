#!/usr/bin/env python3
"""Compare the published Figma library with design-system/figma-manifest.json.

Needs FIGMA_TOKEN (a Figma personal access token with file read scope).
Uses only Figma REST endpoints available on every plan:
  GET /v1/files/:key?depth=1          (lastModified, version)
  GET /v1/files/:key/components       (published components and variants)
  GET /v1/files/:key/component_sets   (published component sets)

Writes a markdown report to stdout. Exit 0 = in sync, 2 = differences found, 1 = error.
Variables (colour, spacing, radius) need the Enterprise-only Variables API, so token changes are
picked up by the scheduled Claude sync instead (see CLAUDE.md).
"""
import json
import os
import sys
import urllib.request
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "design-system", "figma-manifest.json")
KEY = "4hU3YmWKFZsqI8akLIyTVJ"


def get(path):
    req = urllib.request.Request("https://api.figma.com/v1" + path, headers={"X-Figma-Token": os.environ["FIGMA_TOKEN"]})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    if not os.environ.get("FIGMA_TOKEN"):
        print("FIGMA_TOKEN is not set — skipping.")
        return 0
    manifest = json.load(open(MANIFEST, encoding="utf-8"))
    known = {c["figma"]: c for c in manifest["components"]}
    meta = get(f"/files/{KEY}?depth=1")
    comps = get(f"/files/{KEY}/components")["meta"]["components"]
    sets = get(f"/files/{KEY}/component_sets")["meta"]["component_sets"]

    variants = defaultdict(int)
    standalone = {}
    for c in comps:
        sid = (c.get("containing_frame") or {}).get("containingComponentSet")
        if sid:
            variants[sid["name"].strip()] += 1
        else:
            standalone[c["name"].strip()] = c
    published = {s["name"].strip(): {"variants": variants.get(s["name"].strip(), 0), "description": s.get("description", ""), "updated": s.get("updated_at")} for s in sets}
    for n, c in standalone.items():
        published.setdefault(n, {"variants": 0, "description": c.get("description", ""), "updated": c.get("updated_at")})

    added = sorted(n for n in published if n not in known)
    removed = sorted(n for n in known if n not in published and known[n].get("code") not in ("figma-only",))
    changed = sorted(n for n in published if n in known and published[n]["variants"] != known[n].get("variants", 0))
    newer = sorted(n for n in published if n in known and (published[n]["updated"] or "") > manifest.get("synced", ""))

    out = [f"# Figma 변경 확인", "", f"- 파일: [Setterfit Design System]({manifest['file']})",
           f"- Figma 마지막 수정: {meta.get('lastModified')} · 저장소 마지막 동기화: {manifest.get('synced')}", ""]
    if added:
        out += ["## 새 컴포넌트 (저장소에 md 없음)", ""] + [f"- `{n}` — {published[n]['description'] or '설명 없음'}" for n in added] + [""]
    if removed:
        out += ["## Figma에서 사라진 컴포넌트", ""] + [f"- `{n}` → 코드 `{known[n].get('code')}`" for n in removed] + [""]
    if changed:
        out += ["## variant 수가 바뀐 컴포넌트", ""] + [f"- `{n}`: {known[n].get('variants')} → {published[n]['variants']}" for n in changed] + [""]
    if newer:
        out += ["## 마지막 동기화 뒤에 다시 게시된 컴포넌트", ""] + [f"- `{n}` ({published[n]['updated'][:10]})" for n in newer] + [""]
    diff = bool(added or removed or changed or newer)
    out += ["---", "동기화하려면 Claude에게 \"세터핏 디자인시스템 Figma에서 동기화해줘\"라고 하거나, 매주 도는 예약 작업을 기다려요." if diff else "변경 없음."]
    print("\n".join(out))
    return 2 if diff else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # network or auth errors
        print(f"Figma 확인 실패: {e}")
        sys.exit(1)
