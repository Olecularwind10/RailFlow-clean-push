---
name: RailFlow Operational Interface
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#42474e'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#72777e'
  outline-variant: '#c2c7ce'
  surface-tint: '#396285'
  primary: '#00263f'
  on-primary: '#ffffff'
  primary-container: '#0b3c5d'
  on-primary-container: '#7fa7cd'
  inverse-primary: '#a3cbf2'
  secondary: '#545f73'
  on-secondary: '#ffffff'
  secondary-container: '#d5e0f8'
  on-secondary-container: '#586377'
  tertiary: '#001f5d'
  on-tertiary: '#ffffff'
  tertiary-container: '#00328b'
  on-tertiary-container: '#7f9fff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#cee5ff'
  primary-fixed-dim: '#a3cbf2'
  on-primary-fixed: '#001d32'
  on-primary-fixed-variant: '#1f4a6c'
  secondary-fixed: '#d8e3fb'
  secondary-fixed-dim: '#bcc7de'
  on-secondary-fixed: '#111c2d'
  on-secondary-fixed-variant: '#3c475a'
  tertiary-fixed: '#dbe1ff'
  tertiary-fixed-dim: '#b4c5ff'
  on-tertiary-fixed: '#00174b'
  on-tertiary-fixed-variant: '#003ea8'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
  border-structural: '#D1D5DB'
  border-subtle: '#E5E7EB'
  surface-card: '#FFFFFF'
  text-primary: '#1F2937'
  text-secondary: '#4B5563'
  text-muted: '#6B7280'
  status-critical-red: '#B91C1C'
  status-critical-bg: '#FEF2F2'
  status-warning-amber: '#D97706'
  status-warning-bg: '#FFFBEB'
  status-success-green: '#15803D'
  status-success-bg: '#F0FDF4'
  status-neutral-blue: '#1D4ED8'
  status-neutral-bg: '#EFF6FF'
  dept-engineering: '#0284C7'
  dept-signal: '#7C3AED'
  dept-traction: '#D97706'
typography:
  headline-xl:
    fontFamily: Work Sans
    fontSize: 1.75rem
    fontWeight: '700'
    lineHeight: 2.25rem
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Work Sans
    fontSize: 1.375rem
    fontWeight: '600'
    lineHeight: 1.875rem
    letterSpacing: -0.015em
  headline-md:
    fontFamily: Work Sans
    fontSize: 1.125rem
    fontWeight: '600'
    lineHeight: 1.625rem
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Inter
    fontSize: 1rem
    fontWeight: '400'
    lineHeight: 1.5rem
  body-md:
    fontFamily: Inter
    fontSize: 0.875rem
    fontWeight: '400'
    lineHeight: 1.25rem
  body-sm:
    fontFamily: Inter
    fontSize: 0.75rem
    fontWeight: '400'
    lineHeight: 1.125rem
  label-tabular:
    fontFamily: JetBrains Mono
    fontSize: 0.8125rem
    fontWeight: '500'
    lineHeight: 1.125rem
    letterSpacing: -0.01em
  label-code:
    fontFamily: JetBrains Mono
    fontSize: 0.75rem
    fontWeight: '600'
    lineHeight: 1rem
    letterSpacing: 0.02em
  label-badge:
    fontFamily: Inter
    fontSize: 0.6875rem
    fontWeight: '700'
    lineHeight: 0.875rem
    letterSpacing: 0.04em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-dense: 0.5rem
  margin: 1rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 0.75rem
  space-lg: 1rem
  space-xl: 1.5rem
  space-2xl: 2rem
---

## Brand & Style

The design system is constructed for critical railway infrastructure management, specifically tailored for Indian Railways Section Controllers, Track Planners (P.Way), Signalling & Telecommunication (S&T) engineers, and Traction Distribution (TRD) directors. The environment demands zero cognitive ambiguity, immediate fault recognition, and extreme operational clarity under round-the-clock shift conditions.

### Design Movement & Aesthetic
- **Mission-Critical Enterprise Modernism:** Blending utilitarian operational density with contemporary high-contrast data visualization.
- **Tone:** Authoritative, disciplined, transparent, and structurally rigorous.
- **Physical Context:** Engineered for variable lighting environments, ranging from dimly lit central control rooms to harsh ambient daylight at divisional depot workstations. Must maintain razor-sharp contrast on multi-monitor 1080p and 1440p industrial displays without visual fatigue.

## Colors

The palette establishes an authoritative hierarchy centered on deep operational hues and absolute contrast compliance (WCAG 2.1 AA and AAA targets).

- **Primary (`#0B3C5D` - Deep Navy Blue):** Reserved for global mastheads, primary operational toolbars, persistent structural anchors, and focal action triggers. Establishes institutional gravitas.
- **Secondary (`#1E293B` - Slate Navy):** Deployed for sub-navigation, secondary headers, timeline axis markers, and heavy structural framing.
- **Tertiary (`#2563EB` - Cobalt):** Interactive accent used for candidate selection windows, active filters, and informational links.
- **Neutral (`#F8FAFC` - Light Slate Canvas):** Cool, glare-reducing canvas tone that separates isolated interactive surfaces from the structural baseline.

### Triple-Encoded Status Rules
Status communicates safety-critical conditions through three non-negotiable vectors:
1. **Geometric Iconography:** Distinctive SVG silhouettes (Triangle alert for Critical, Diamond warning for Amber, Circle check for Green).
2. **Explicit Text:** Clear uppercase wording (`CRITICAL`, `OVERDUE`, `CONFLICT`, `APPROVED`, `OPTIMAL`).
3. **Contrast-Compliant Token Pairings:**
   - **Critical Red (`#B91C1C` on `#FEF2F2`):** Unscheduled high-risk track fractures, signal failures, or hard constraint violations. Minimum contrast ratio > 4.5:1.
   - **Cautionary Amber (`#D97706` on `#FFFBEB`):** Conflicted train paths, goods headway compression, or resource contention.
   - **Operational Green (`#15803D` on `#F0FDF4`):** Approved possessions, verified clear intervals, and locked maintenance plans.

## Typography

Typography enforces high tabular scanability and eliminates reading errors across dense operational data grids.

- **Work Sans (Structural & Section Heads):** Direct, grounded sans-serif with industrial authority and structural clarity. Ensures high readability on headers without occupying excessive vertical rhythm.
- **Inter (Interface & Data Proportions):** Neutral, utilitarian body typography. Excellent x-height prevents character collision when reading multi-line failure explanations or CP-SAT optimization logs.
- **JetBrains Mono (Identifiers, Timestamps, Asset Codes):** Applied strictly to corridor chainage (`KM 128/4-8`), train numbers (`12951 RAJDHANI`), block durations (`03h 45m`), and priority weights (`P-94.2`). Tabular numbers align perfectly in columnar matrices.

## Layout & Spacing

The platform uses a modular fluid grid combined with compact industrial data panels. The layout is optimized to display complex data sets—such as corridor occupancy charts, task queues, and solver telemetry—simultaneously without horizontal browser scrolling.

### Spacing Philosophy
- Strict 4px/8px coordinate base.
- **Compact Density:** Default layout tokens prioritize information density (`space-sm: 0.5rem`, `space-md: 0.75rem`) to maximize visible track capacity and task items per screen.
- **Form Factor Adaptations:**
  - **Desktop / Wall Displays (≥ 1280px):** Multi-column split views (Asset Tree: 260px fixed, Corridor Time-Distance Canvas: flexible 1fr, Schedule Inspector: 360px fixed).
  - **Tablet Field Terminals (768px – 1279px):** Inspector slides into an accessible overlay drawer; data tables switch to horizontally scrollable priority views.

## Elevation & Depth

To maximize clarity under industrial glare, depth is achieved primarily through **crisp borders and tonal layer separation**, avoiding heavy, diffused drop shadows.

- **Base Canvas:** `#F8FAFC` flat surface.
- **Card Tier 1 (Resting):** Pure `#FFFFFF` background with a crisp 1px `#D1D5DB` border. Zero elevation blur.
- **Card Tier 2 (Selected / Active Operational Item):** Pure `#FFFFFF` with a 1px `#0B3C5D` border and an subtle micro-shadow: `0 1px 3px rgba(11, 60, 93, 0.12)`.
- **Modals / Critical Overlays:** `#FFFFFF` surrounded by a solid 2px `#1E293B` stroke, floating above a backdrop scrim (`rgba(15, 23, 42, 0.6)`).
- **Interactive Focus States:** Distinct 2px solid `#2563EB` offset ring with `2px` white space separation (`outline: 2px solid #2563EB; outline-offset: 2px;`).

## Shapes

The design system uses a strict **Soft (`roundedness: 1`)** geometric language. 

- **Containers & Data Panels:** `0.25rem` (4px) border radius. Promotes structural alignment across tabular interfaces and avoids wasted screen space.
- **Badges & Chips:** `0.25rem` (4px) or square-cornered labels for absolute visual firmness. No pill shapes or overly rounded playful geometries.
- **Buttons & Form Inputs:** Uniform `0.25rem` (4px) radius.

## Components

### 1. Data Tables & Tabular Logs
- **Header:** Background `#0B3C5D`, text `#FFFFFF`, uppercase `label-code` typography, `0.5rem` vertical padding.
- **Rows:** Alternating clean backgrounds (`#FFFFFF` to `#F8FAFC`), bordered with `#E5E7EB`.
- **Row Height:** Dense mode `32px`, standard mode `40px`.
- **Cell Content:** Left-align alphanumeric text, right-align numeric scores/timestamps using `label-tabular`.

### 2. Status Badges (Triple-Encoded)
- **Markup:** Must include an inline SVG status indicator (12x12px), an all-caps text label, and the semantic background-to-border token set.
- **Tokens:**
  - *Critical:* Background `#FEF2F2`, border `1px solid #B91C1C`, text `#B91C1C`.
  - *Amber / Conflict:* Background `#FFFBEB`, border `1px solid #D97706`, text `#D97706`.
  - *Approved / Normal:* Background `#F0FDF4`, border `1px solid #15803D`, text `#15803D`.

### 3. Action Buttons
- **Primary Operational Button:** Solid `#0B3C5D` background, text `#FFFFFF`, hover `#1E293B`, active `#08283E`. Crisp 4px radius.
- **Destructive / Emergency Re-plan:** Solid `#B91C1C` background, text `#FFFFFF`, hover `#991B1B`.
- **Secondary / Outline:** White `#FFFFFF` background, 1px solid `#D1D5DB`, text `#1F2937`, hover background `#F1F5F9`.

### 4. Input Fields & Form Controls
- **Field Base:** Height `36px`, background `#FFFFFF`, border `1px solid #D1D5DB`, text `#1F2937`, `0.5rem` internal padding.
- **Focus:** Border color `#2563EB`, outer ring `2px solid rgba(37, 99, 235, 0.2)`.
- **Checkboxes & Radios:** High-contrast 2px border `#4B5563`, check icon solid `#0B3C5D`.

### 5. Cards & Asset Panels
- **Structure:** Background `#FFFFFF`, 1px solid `#D1D5DB`, radius `4px`.
- **Panel Header:** Border-bottom `1px solid #E5E7EB`, padding `0.75rem 1rem`, displaying asset chainage, department tag, and maintenance priority score.

### 6. Departmental Identifier Chips
- **Engineering (P.Way):** Left border accent `3px solid #0284C7`, text `#0369A1`.
- **S&T (Signalling):** Left border accent `3px solid #7C3AED`, text `#6D28D9`.
- **TRD (Traction):** Left border accent `3px solid #D97706`, text `#B45309`.