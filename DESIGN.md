---
name: Cricket AI Design System
colors:
  surface: '#f9f9f9'
  surface-dim: '#dadada'
  surface-bright: '#f9f9f9'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f3'
  surface-container: '#eeeeee'
  surface-container-high: '#e8e8e8'
  surface-container-highest: '#e2e2e2'
  on-surface: '#1a1c1c'
  on-surface-variant: '#41493e'
  inverse-surface: '#2f3131'
  inverse-on-surface: '#f0f1f1'
  outline: '#717a6d'
  outline-variant: '#c0c9bb'
  surface-tint: '#2a6b2c'
  primary: '#00450d'
  on-primary: '#ffffff'
  primary-container: '#1b5e20'
  on-primary-container: '#90d689'
  inverse-primary: '#91d78a'
  secondary: '#5d5f5b'
  on-secondary: '#ffffff'
  secondary-container: '#e0e0db'
  on-secondary-container: '#62635f'
  tertiary: '#174321'
  on-tertiary: '#ffffff'
  tertiary-container: '#2f5b36'
  on-tertiary-container: '#a0d1a2'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#acf4a4'
  primary-fixed-dim: '#91d78a'
  on-primary-fixed: '#002203'
  on-primary-fixed-variant: '#0c5216'
  secondary-fixed: '#e3e3de'
  secondary-fixed-dim: '#c6c7c2'
  on-secondary-fixed: '#1a1c19'
  on-secondary-fixed-variant: '#454744'
  tertiary-fixed: '#bdefbe'
  tertiary-fixed-dim: '#a2d3a4'
  on-tertiary-fixed: '#002109'
  on-tertiary-fixed-variant: '#24502c'
  background: '#f9f9f9'
  on-background: '#1a1c1c'
  surface-variant: '#e2e2e2'
typography:
  headline-lg:
    fontFamily: Lexend
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Lexend
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Lexend
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Lexend
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-lg:
    fontFamily: Lexend
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: Lexend
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.5px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  container-max-width: 800px
  chat-gutter: 20px
---

## Brand & Style
The brand personality is authoritative yet accessible, positioning itself as a sophisticated digital companion for the modern cricket enthusiast. This design system balances the heritage of the sport with high-performance AI capabilities.

The design style is **Corporate / Modern**, specifically blending the functional rigour of Material Design 3 with the aesthetic refinement and "deference to content" philosophy of the Apple Human Interface Guidelines. The UI focuses on high legibility, generous whitespace to reduce cognitive load during complex data analysis, and a tactile sense of depth that makes the interface feel responsive and premium.

## Colors
The palette is rooted in "Deep Cricket Green," evoking the prestige of the outfield and traditional club aesthetics. 

- **Primary:** Deep Cricket Green (#1B5E20) is used for key actions, active states, and brand-critical elements.
- **Secondary/Background:** An "Off-white" (#F5F5F0) provides a softer, more paper-like reading experience than pure white, reducing eye strain.
- **Surface:** Pure White (#FFFFFF) is reserved for elevated cards and chat bubbles to create clear visual separation from the off-white background.
- **Accent:** A subtle Golden Yellow (#FFC107) is used sparingly for highlights, such as match-winning moments or critical stats.

## Typography
**Lexend** is chosen for its specific design intent: to reduce visual noise and improve reading speed. In a cricket context, where users consume dense statistics and rapid-fire updates, its clear character separation and athletic, modern aesthetic are ideal.

Headlines use a tighter letter-spacing and heavier weight to command attention, while body text maintains a generous line height for maximum readability during long AI-generated match summaries. Labels use Medium weights to ensure they remain legible even at small scales on data-heavy scorecards.

## Layout & Spacing
The layout follows a **Fixed Grid** approach for the chat interface to maintain a "distraction-free" environment, centering content within a maximum width of 800px to keep line lengths optimal for reading.

A strict **8dp-based rhythm** governs all spatial relationships. Vertical spacing between different speaker messages is 24px (lg), while spacing between related elements within a message (like a text block and a statistical table) is 16px (md). Margins are fluid on mobile but snap to defined safe areas to ensure UI elements never touch the edge of the display, mirroring the HII clarity principles.

## Elevation & Depth
Depth is communicated through **Ambient Shadows** and **Tonal Layers**. Following Material Design 3 logic, the background is the lowest layer (Level 0).

- **Chat Bubbles & Cards:** Use a subtle, diffused shadow (0px 4px 12px rgba(0,0,0,0.05)) to appear slightly "lifted" above the off-white background.
- **Input Field:** Located at the bottom of the viewport, the input area uses a soft backdrop blur (Glassmorphism) when content scrolls behind it, combined with a Level 2 elevation to remain the focal point of interaction.
- **Deference:** Shadows are desaturated (using a hint of the primary green in the shadow color) to ensure they feel like a natural part of the environment rather than a harsh overlay.

## Shapes
The shape language uses **Rounded** (Level 2) geometry. This 8px base radius provides a friendly, modern feel that aligns with mobile OS standards.

- **Standard Elements:** Buttons, cards, and input fields use an 8px (0.5rem) radius.
- **Chat Bubbles:** Use a 16px (1rem) radius on most corners, with a smaller 4px radius on the tail-side to indicate the speaker.
- **Chips:** Utilize a Pill-shape (fully rounded) to differentiate them from actionable buttons and emphasize their role as filters or tags.

## Components
- **Buttons:** Primary buttons are solid "Deep Cricket Green" with white Lexend Medium text. Secondary buttons are outlined with a 1.5px stroke.
- **Chips:** Following the Gemini style, chips are purely outlined using a light grey-green stroke. They serve as "Suggested Prompts" (e.g., "Analyze batting stats" or "Recent form").
- **Chat Bubbles:** AI responses are presented on white elevated cards; user messages are presented in a light tonal variant of the primary green without shadows to show hierarchy.
- **Input Field:** A floating, pill-shaped container at the bottom of the screen. It features a "clean" look with no heavy borders—only a subtle shadow and a persistent "Send" icon.
- **Scorecard Widgets:** Specialized cards used within the chat stream. These use a 1px internal divider and 8px padding to present data like Strike Rate and Economy in a scannable grid.
- **Lists:** Clean, borderless list items with 16px vertical padding and chevron indicators for "Drill-down" statistics.