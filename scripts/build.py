#!/usr/bin/env python3
"""Build and check the SetterFit design system.

Reads design-system/ (the source, mirrored 1:1 into the Claude Design system) and writes generated/:
  tokens.css   CSS custom properties + type classes for the frontend
  tokens.ts    the same values as a typed object
  flutter/sf_tokens.dart  the same values for Flutter (SfColor, SfSpacing, SfRadius, SfShadow, SfText)
  tokens.md    token tables people read
  components.md  component index (code name, Figma name, summary)

  python3 scripts/build.py          # write generated/
  python3 scripts/build.py --check  # validate; exit 1 on errors or if generated/ is out of date
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DS = os.path.join(ROOT, "design-system")
OUT = os.path.join(ROOT, "generated")
errors = []


def load_tokens():
    with open(os.path.join(DS, "tokens.json"), encoding="utf-8") as f:
        return json.load(f)


def resolve(colors, value, depth=0):
    if depth > 16:
        raise ValueError("alias chain too deep")
    if value.startswith("{"):
        name = value[1:-1]
        if name not in colors:
            raise KeyError(name)
        return resolve(colors, colors[name], depth + 1)
    return value


def validate(t):
    names = {}
    for fam in ("color", "spacing", "radius", "shadow"):
        for tok in t.get(fam, {}).get("tokens", []):
            n = tok["name"]
            if not re.match(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$", n):
                errors.append(f"tokens: bad name '{n}'")
            if n in names:
                errors.append(f"tokens: '{n}' defined in {names[n]} and {fam}")
            names[n] = fam
            if not tok.get("usage"):
                errors.append(f"tokens: '{n}' has no usage note")
    colors = {c["name"]: c["value"] for c in t["color"]["tokens"]}
    for n, v in colors.items():
        try:
            r = resolve(colors, v)
            if not re.match(r"^#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$", r):
                errors.append(f"tokens: '{n}' resolves to non-hex '{r}'")
        except KeyError as e:
            errors.append(f"tokens: '{n}' aliases missing token '{e.args[0]}'")
    return colors


def components():
    rows = []
    for d in sorted(glob.glob(os.path.join(DS, "components", "*", ""))):
        name = os.path.basename(os.path.dirname(d))
        if name == "Cover":
            continue
        readme = os.path.join(d, "README.md")
        if not os.path.exists(readme):
            errors.append(f"components/{name}: README.md missing")
            continue
        text = open(readme, encoding="utf-8").read()
        lines = [l for l in text.splitlines() if l.strip()]
        summary = lines[1] if len(lines) > 1 else ""
        m = re.search(r"Figma: `([^`]*)`", text)
        if not m:
            errors.append(f"components/{name}: no 'Figma:' line")
        if not os.path.exists(os.path.join(d, "preview.html")):
            errors.append(f"components/{name}: preview.html missing")
        rows.append((name, m.group(1) if m else "", summary))
    bundle = open(os.path.join(DS, "components", "bundle.js"), encoding="utf-8").read()
    header = json.loads(re.match(r"/\* @ds-bundle: (\{.*?\}) \*/", bundle).group(1))
    exported = {c["name"] for c in header["components"]}
    for name, _, _ in rows:
        if name not in exported:
            errors.append(f"components/{name}: not exported in bundle.js header")
    if re.search(r"</script|<!--", bundle, re.I):
        errors.append("bundle.js contains '</script' or '<!--'")
    return rows


def render(t, colors, rows):
    css = ["/* SetterFit tokens — generated from design-system/tokens.json by scripts/build.py. Do not edit. */", ":root {"]
    for c in t["color"]["tokens"]:
        v = c["value"]
        css.append(f"  --{c['name']}: {'var(--' + v[1:-1] + ')' if v.startswith('{') else v};")
    for fam in ("spacing", "radius", "shadow"):
        for tok in t[fam]["tokens"]:
            css.append(f"  --{tok['name']}: {tok['value']};")
    for k, v in t["type"]["families"].items():
        css.append(f"  --font-{k}: {v};")
    css.append("}")
    for g in t["type"]["groups"]:
        for s in g["styles"]:
            fam = s.get("family", g["family"])
            css.append(f".{s['name']} {{ font-family: var(--font-{fam}); font-size: {s['fontSize']}; line-height: {s['lineHeight']}; font-weight: {s['fontWeight']}; letter-spacing: {s.get('letterSpacing', '0')}; }}")
    for f in t["type"].get("fonts", []):
        css.append(f"@font-face {{ font-family: '{f['family']}'; src: url('../design-system/{f['file']}') format('woff2'); font-weight: {f['weight']}; font-display: swap; }}")

    def camel(n):
        p = n.split("-")
        return p[0] + "".join(x[:1].upper() + x[1:] for x in p[1:])
    ts = ["// SetterFit tokens — generated from design-system/tokens.json by scripts/build.py. Do not edit.", "export const color = {"]
    for c in t["color"]["tokens"]:
        ts.append(f"  {camel(c['name'])}: '{resolve(colors, c['value'])}',")
    ts.append("} as const;")
    for fam in ("spacing", "radius", "shadow"):
        ts.append(f"export const {fam} = {{")
        for tok in t[fam]["tokens"]:
            v = tok["value"]
            ts.append(f"  {camel(tok['name'])}: {int(v[:-2]) if fam != 'shadow' and v.endswith('px') else repr(v)},")
        ts.append("} as const;")
    ts.append("export const typography = {")
    for g in t["type"]["groups"]:
        for s in g["styles"]:
            lh = s["lineHeight"]
            ts.append(f"  {camel(s['name'])}: {{ fontFamily: '{g['family']}', fontSize: {int(s['fontSize'][:-2])}, lineHeight: {repr(lh) if isinstance(lh, str) else lh}, fontWeight: {s['fontWeight']}, letterSpacing: '{s.get('letterSpacing', '0')}' }},")
    ts.append("} as const;")

    def dart_color(hexv):
        h = hexv.lstrip("#")
        if len(h) == 6:
            h = "ff" + h
        elif len(h) == 8:
            h = h[6:] + h[:6]
        return "Color(0x" + h.upper() + ")"
    dart = ["// SetterFit tokens — generated from design-system/tokens.json by scripts/build.py. Do not edit.",
            "// ignore_for_file: constant_identifier_names", "import 'package:flutter/painting.dart';", "",
            "/// 색. 위젯에는 시맨틱 이름(textPrimary, surfaceSecondarySubtle…)만 써요.", "abstract final class SfColor {"]
    for c in t["color"]["tokens"]:
        dart.append(f"  static const {camel(c['name'])} = {dart_color(resolve(colors, c['value']))};")
    dart += ["}", "", "abstract final class SfSpacing {"]
    dart += [f"  static const double {camel(x['name']).replace('spacing', 's')} = {x['value'][:-2]};" for x in t["spacing"]["tokens"]]
    dart += ["}", "", "abstract final class SfRadius {"]
    dart += [f"  static const double {camel(x['name']).replace('radius', 'r')} = {x['value'][:-2]};" for x in t["radius"]["tokens"]]
    dart += ["}", "", "abstract final class SfShadow {"]
    for x in t["shadow"]["tokens"]:
        parts = x["value"].split()
        ox, oy, blur, spread, col = [p[:-2] for p in parts[:4]] + [parts[4]]
        dart.append(f"  static const {camel(x['name']).replace('shadow', 'shadow')} = [BoxShadow(offset: Offset({ox}, {oy}), blurRadius: {blur}, spreadRadius: {spread}, color: {dart_color(col)})];")
    dart += ["}", "", "/// 타입 스타일. 폰트: Pretendard(sans), Google Sans Flex(en).", "abstract final class SfText {"]
    for g in t["type"]["groups"]:
        fam = "Google Sans Flex" if g["family"] == "en" else "Pretendard"
        for s in g["styles"]:
            size = float(s["fontSize"][:-2]); lh = s["lineHeight"]
            height = round(float(lh[:-2]) / size, 4) if isinstance(lh, str) and lh.endswith("px") else lh
            ls = s.get("letterSpacing", "0"); ls = round(float(ls[:-2]) * size, 2) if ls.endswith("em") else 0
            w = {400: "w400", 500: "w500", 600: "w600", 700: "w700"}[s["fontWeight"]]
            dart.append(f"  static const {camel(s['name'])} = TextStyle(fontFamily: '{fam}', fontSize: {size:g}, height: {height}, fontWeight: FontWeight.{w}, letterSpacing: {ls});")
    dart.append("}")

    md = ["# 토큰", "", "> `design-system/tokens.json`에서 자동 생성돼요. 직접 고치지 마세요.", "", "컴포넌트에는 **시맨틱 토큰**만 써요.", "", "## 시맨틱 색", "", "| 토큰 | 값 | 참조 | 쓰임 |", "| --- | --- | --- | --- |"]
    for c in t["color"]["tokens"]:
        if c["value"].startswith("{") or c["name"] == "overlay-dim":
            md.append(f"| `{c['name']}` | `{resolve(colors, c['value'])}` | {c['value'].strip('{}') if c['value'].startswith('{') else '—'} | {c['usage']} |")
    md += ["", "## Atomic 색", "", "| 토큰 | 값 |", "| --- | --- |"]
    md += [f"| `{c['name']}` | `{c['value']}` |" for c in t["color"]["tokens"] if not c["value"].startswith("{") and c["name"] != "overlay-dim"]
    md += ["", "## 타입 스타일", "", "| 클래스 | 크기 / 행간 / 굵기 / 자간 | 쓰임 |", "| --- | --- | --- |"]
    for g in t["type"]["groups"]:
        for s in g["styles"]:
            md.append(f"| `.{s['name']}` | {s['fontSize']} / {s['lineHeight']} / {s['fontWeight']} / {s.get('letterSpacing', '0')} | {s.get('usage', '')} |")
    for fam, title in (("spacing", "간격"), ("radius", "모서리"), ("shadow", "그림자")):
        md += ["", f"## {title}", "", "| 토큰 | 값 | 쓰임 |", "| --- | --- | --- |"]
        md += [f"| `{x['name']}` | `{x['value']}` | {x['usage']} |" for x in t[fam]["tokens"]]

    cm = ["# 컴포넌트 목록", "", "> `design-system/components/*/README.md`에서 자동 생성돼요.", "", "| 코드 | Figma | 요약 |", "| --- | --- | --- |"]
    cm += [f"| [{n}](../design-system/components/{n}/README.md) | `{f}` | {s} |" for n, f, s in rows]
    return {"flutter/sf_tokens.dart": "\n".join(dart) + "\n", "tokens.css": "\n".join(css) + "\n", "tokens.ts": "\n".join(ts) + "\n", "tokens.md": "\n".join(md) + "\n", "components.md": "\n".join(cm) + "\n"}


def main():
    check = "--check" in sys.argv
    t = load_tokens()
    colors = validate(t)
    rows = components()
    files = render(t, colors, rows)
    stale = []
    os.makedirs(os.path.join(OUT, "flutter"), exist_ok=True)
    for name, text in files.items():
        p = os.path.join(OUT, name)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != text:
            if check:
                stale.append(name)
            else:
                open(p, "w", encoding="utf-8").write(text)
    for e in errors:
        print("ERROR", e)
    for s in stale:
        print("STALE generated/" + s + " — run: python3 scripts/build.py")
    print(f"{len(t['color']['tokens'])} colors, {sum(len(g['styles']) for g in t['type']['groups'])} type styles, {len(rows)} components")
    sys.exit(1 if errors or stale else 0)


if __name__ == "__main__":
    main()
