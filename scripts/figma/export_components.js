// Run with Figma MCP `use_figma` on the Setterfit Design System file (4hU3YmWKFZsqI8akLIyTVJ).
// Returns the component inventory that design-system/figma-manifest.json stores.
// Output stays under the 48 KB use_figma return limit.
const page = figma.root.children[0];
await page.loadAsync();
const nodes = page.findAll(n => n.type === 'COMPONENT_SET' || (n.type === 'COMPONENT' && n.parent.type !== 'COMPONENT_SET'));
const out = nodes.map(n => ({
  name: n.name,
  id: n.id,
  key: n.key,
  description: (n.description || '').slice(0, 200),
  variants: n.type === 'COMPONENT_SET' ? n.children.map(v => v.name) : [],
  size: Math.round(n.type === 'COMPONENT_SET' ? (n.defaultVariant || n.children[0]).width : n.width) + 'x' +
        Math.round(n.type === 'COMPONENT_SET' ? (n.defaultVariant || n.children[0]).height : n.height)
}));
return { file: '4hU3YmWKFZsqI8akLIyTVJ', count: out.length, components: out };
