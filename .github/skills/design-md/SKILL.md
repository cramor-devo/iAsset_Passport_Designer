---
name: design-md
description: |
  Create and manage DESIGN.md files. Useful for capturing design direction, tokens, and visual rules in a single source of truth.
triggers:
  - "design.md"
  - "design doc"
  - "design tokens doc"
  - "visual rules doc"
od:
  mode: design-system
  category: design-systems
  upstream: "https://github.com/google-labs-code/skills"
---

# design-md

Create or update a repository's `DESIGN.md` as a concise source of truth for its visual system.

## Workflow

1. Inspect the existing UI, styles, assets, and product documentation. Record only design choices supported by the implementation or an explicit product decision; mark unresolved choices as open questions.
2. Extract reusable tokens from the existing styles: color roles and values, type families and scale, spacing, sizing, radii, borders, shadows, and breakpoints. Preserve existing token names where possible, and distinguish semantic roles (such as `text-muted`) from raw palette values.
3. Write or update `DESIGN.md` with:
   - Product and audience context, plus the visual principles that guide decisions.
   - A token table with name, value, and intended use.
   - Typography, layout, responsive behavior, component states, imagery, and motion rules.
   - Accessibility requirements, including contrast, focus visibility, and reduced motion.
   - Concrete examples or links to the source files that establish each rule.
4. Before editing, compare the proposed guidance with current screens and styles. Resolve contradictions in code only when requested; otherwise document them as inconsistencies to address.
5. After editing, verify that each token and rule is accurate, internally consistent, and specific enough to apply. Keep the document focused on reusable decisions rather than a description of every page.

When no `DESIGN.md` exists, create it at the repository root. Update it alongside future design-system changes, and remove or revise rules when the implementation changes. Do not invent token values or overwrite an existing design direction without evidence.
