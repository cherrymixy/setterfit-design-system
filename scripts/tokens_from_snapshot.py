#!/usr/bin/env python3
"""Turn a Figma variables/styles snapshot into design-system/tokens.json.

1. Run scripts/figma/export_tokens.js with Figma MCP `use_figma` and save the result as
   scripts/figma/snapshot.tokens.json
2. python3 scripts/tokens_from_snapshot.py   (keeps existing usage notes; new tokens take the Figma description)
3. python3 scripts/build.py

Prints what was added, changed and removed so it can go in the PR description.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, "scripts", "figma", "snapshot.tokens.json")
TOK = os.path.join(ROOT, "design-system", "tokens.json")
SKIP = re.compile(r"^Extra/(os/|spec-marker)")
W = {"Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700}
GROUP_USE = {"Title": "화면 제목(온보딩·결과 화면).", "Heading": "시트 제목, 카드 헤드라인, 섹션 제목.", "Body L": "흐름 본문, 입력값, 매장명.",
             "Body": "버튼 라벨, 리스트 본문.", "Caption": "보조 정보, 배지, 메타.", "Micro": "탭 라벨, 작은 배지, 카드명 보조."}


def css(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def atomic_name(n):
    m = re.match(r"^Extra/gradient/(?:card|chip|union)-([0-9a-f]{6})$", n)
    if m:
        return "art-" + m.group(1)
    return css(n)


def main():
    snap = json.load(open(SNAP, encoding="utf-8"))
    old = json.load(open(TOK, encoding="utf-8"))
    old_use = {t["name"]: t.get("usage") for fam in ("color", "spacing", "radius", "shadow") for t in old[fam]["tokens"]}
    old_val = {t["name"]: t["value"] for fam in ("color", "spacing", "radius", "shadow") for t in old[fam]["tokens"]}
    old_styles = {s["name"]: s for g in old["type"]["groups"] for s in g["styles"]}

    sem, atom, spacing, radius = [], [], [], []
    for coll, name, val, alias, desc in snap["vars"]:
        if coll == "Semantic Color":
            n = css(name)
            if not alias:
                v = val
            elif re.match(r"^(Gray|Blue|Red|Orange|Green|Yellow|Violet)/|^White$|^Black$|^Extra/", alias):
                v = "{" + atomic_name(alias) + "}"
            else:
                v = "{" + css(alias) + "}"
            sem.append({"name": n, "value": v, "usage": old_use.get(n) or f"{desc} Figma: {name}{' → ' + alias if alias else ''}."})
        elif coll == "Atomic Color" and not SKIP.match(name):
            n = atomic_name(name)
            use = old_use.get(n) or (f"Atomic {name}. 컴포넌트에는 시맨틱 토큰을 써요." if not n.startswith("art-") else "카드 플레이트 아트 전용(Card / Thumbnail). UI 색으로 쓰지 않아요.")
            atom.append({"name": n, "value": val, "usage": use})
        elif coll == "Spacing":
            n = name if name.startswith("spacing-") else "spacing-" + css(name)
            spacing.append({"name": n, "value": f"{val}px", "usage": old_use.get(n) or "간격."})
        elif coll == "Radius":
            n = name if name.startswith("radius-") else "radius-" + css(name)
            radius.append({"name": n, "value": "999px" if n == "radius-full" else f"{val}px", "usage": old_use.get(n) or "모서리."})
    key = lambda t: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", t["name"])]
    spacing.sort(key=key)
    radius.sort(key=lambda t: (t["name"] == "radius-full", key(t)))

    groups = {}
    for name, fam, style, size, lh, ls in snap["ts"]:
        en = name.startswith("EN / ")
        base = name[5:] if en else name
        sname = ("en-" if en else "") + css(base)
        g = "EN" if en else base.split("/")[0]
        o = old_styles.get(sname, {})
        groups.setdefault(g, []).append({"name": sname, "fontSize": f"{size}px", "lineHeight": 1.2 if lh == "auto" else lh, "fontWeight": W.get(style, 400),
                                         "letterSpacing": f"{ls / 100:g}em" if ls else "0", "sample": o.get("sample", "놓치는 혜택 없이, 나답게"),
                                         "usage": o.get("usage") or (GROUP_USE.get(g, "") + f" Figma: {name}.")})
    order = ["Title", "Heading", "Body L", "Body", "Caption", "Micro", "EN"]
    tgroups = [{"name": g, "family": "en" if g == "EN" else "sans", "styles": sorted(groups[g], key=lambda s: -int(s["fontSize"][:-2]))} for g in order if g in groups]

    shadows = []
    for name, val in snap["es"]:
        if not name.startswith("Shadow/") or not val:
            continue
        n = "shadow-" + css(name.split("/")[1].split(" ")[0])
        shadows.append({"name": n, "value": val.lower(), "usage": old_use.get(n) or f"Figma {name}."})

    colors = sem + ([t for t in old["color"]["tokens"] if t["name"] == "overlay-dim"] if not any(t["name"] == "overlay-dim" for t in sem) else []) + atom
    new = dict(old)
    new["color"] = {"themes": old["color"]["themes"], "tokens": colors}
    new["type"] = dict(old["type"], groups=tgroups)
    new["spacing"] = {"tokens": spacing}
    new["radius"] = {"tokens": radius}
    new["shadow"] = {"tokens": shadows}
    new_val = {t["name"]: t["value"] for fam in ("color", "spacing", "radius", "shadow") for t in new[fam]["tokens"]}
    added = sorted(set(new_val) - set(old_val))
    removed = sorted(set(old_val) - set(new_val))
    changed = sorted(n for n in new_val if n in old_val and new_val[n] != old_val[n])
    json.dump(new, open(TOK, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("added:", ", ".join(added) or "-")
    print("changed:", ", ".join(f"{n} {old_val[n]}→{new_val[n]}" for n in changed) or "-")
    print("removed:", ", ".join(removed) or "-")


if __name__ == "__main__":
    main()
