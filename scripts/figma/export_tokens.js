// Run with Figma MCP `use_figma` on the Setterfit Design System file (4hU3YmWKFZsqI8akLIyTVJ).
// Save the returned JSON as scripts/figma/snapshot.tokens.json, then run
//   python3 scripts/tokens_from_snapshot.py && python3 scripts/build.py
const hex = c => { const t = x => Math.round(x * 255).toString(16).padStart(2, '0'); return '#' + t(c.r) + t(c.g) + t(c.b) + (c.a !== undefined && c.a < 0.999 ? t(c.a) : ''); };
const out = { vars: [], ts: [], es: [] };
for (const c of await figma.variables.getLocalVariableCollectionsAsync()) {
  for (const id of c.variableIds) {
    const v = await figma.variables.getVariableByIdAsync(id);
    let val = v.valuesByMode[c.modes[0].modeId], alias = null;
    if (val && val.type === 'VARIABLE_ALIAS') {
      const a = await figma.variables.getVariableByIdAsync(val.id); alias = a.name;
      let rv = a.valuesByMode[Object.keys(a.valuesByMode)[0]];
      while (rv && rv.type === 'VARIABLE_ALIAS') { const r = await figma.variables.getVariableByIdAsync(rv.id); rv = r.valuesByMode[Object.keys(r.valuesByMode)[0]]; }
      val = rv;
    }
    out.vars.push([c.name, v.name, v.resolvedType === 'COLOR' ? hex(val) : val, alias, (v.description || '').slice(0, 160)]);
  }
}
for (const s of await figma.getLocalTextStylesAsync())
  out.ts.push([s.name, s.fontName.family, s.fontName.style, s.fontSize,
    s.lineHeight.unit === 'AUTO' ? 'auto' : (s.lineHeight.unit === 'PIXELS' ? s.lineHeight.value + 'px' : s.lineHeight.value + '%'),
    s.letterSpacing.unit === 'PERCENT' ? s.letterSpacing.value : 0]);
for (const s of await figma.getLocalEffectStylesAsync())
  out.es.push([s.name, s.effects.filter(e => e.type === 'DROP_SHADOW').map(e => `${e.offset.x}px ${e.offset.y}px ${e.radius}px ${e.spread || 0}px ${hex(e.color)}`).join(', ')]);
return out;
