# Shared UI Component Library Specification - LOKNET
## Enterprise React, TypeScript, TailwindCSS & shadcn/ui Component Foundations

---

## 1. Executive Summary
LOKNET’s front-end applications (`citizen-web`, `admin-web`, `developer-portal`) consume a unified, highly aesthetic component design system built under `packages/ui`. This document details the styling tokens, accessibility guidelines, animations, and structures of each core component.

---

## 2. Design Tokens & Styling Foundations

### A. Color Palette (HSL tailwind configurations)
- **Primary**: `hsl(217.2, 91.2%, 59.8%)` (Vibrant Blue - LOKNET Accent)
- **Secondary**: `hsl(215, 20.2%, 65.1%)` (Muted Slate)
- **Background (Dark)**: `hsl(222.2, 84%, 4.9%)` (Glassmorphic Deep Space Dark)
- **Accent**: `hsl(142.1, 70.6%, 45.3%)` (Emerald Green - Resolved states)
- **Destructive**: `hsl(0, 84.2%, 60.2%)` (Crimson Red - Warning states)

### B. Glassmorphism Utilities
All cards and dialogue sheets implement a custom backdrop blur filter:
```css
.glass-panel {
  background: rgba(255, 255, 255, 0.03);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.08);
}
```

---

## 3. Core UI Components Specification

### A. Buttons (`packages/ui/src/components/Button.tsx`)
- **Variants**: `default`, `outline`, `ghost`, `destructive`, `success`.
- **States**: `idle`, `hover`, `active`, `disabled`, `loading` (shows spinner skeleton).
- **Accessibility**: Includes `aria-busy` when loading, and standard keyboard click capabilities (`onKeyDown`).

### B. Inputs & Forms (`packages/ui/src/components/Input.tsx`)
- **Structure**: Styled wrapper containing input fields, label nodes, helper strings, and error indicators.
- **Variant**: Glassmorphic outline.
- **Accessibility**: Explicitly maps label elements to inputs via target `htmlFor` identifiers.

### C. Cards (`packages/ui/src/components/Card.tsx`)
- **Structure**: Title headers, media wrapper slots, description bodies, and button action blocks.
- **Transitions**: Subtle zoom scale animations utilizing `framer-motion` properties:
  ```typescript
  whileHover={{ y: -4, transition: { duration: 0.2 } }}
  ```

### D. Tables (`packages/ui/src/components/Table.tsx`)
- **Structure**: Interactive, paginated tables hosting lists of complaints or budget ledgers.
- **Transitions**: Animates row loading using staggered list cascades.

### E. Dialogs & Modals (`packages/ui/src/components/Dialog.tsx`)
- **Structure**: Overlay bounds, absolute center card boundaries, close triggers, and action grids.
- **Accessibility**: Captures keyboard focus inside dialog container (`FocusTrap`) and closes on `Escape` key hits.

### F. Navigation Structure
- **Sidebar (`Sidebar.tsx`)**: Collapsible panel carrying application paths, user profiles, and localization triggers.
- **Topbar (`Topbar.tsx`)**: Header hosting system alerts, language toggles, profile actions, and text search input.

### G. Maps viewport (`maps/MapboxMap.tsx`)
- **Components**: Vector lines, geolocation markers, and interactive geofencing bounds.
- **Integration**: Wraps Mapbox GL coordinates with canvas controls.

### H. Loading Skeletons (`ChartSkeleton.tsx`)
- **Structure**: Animating pulse shapes simulating charts, forms, and grid cards.
- **Usage**: Displayed dynamically during microservice API data fetches.

---

## 4. Accessibility & Compatibility Standards
- **WCAG 2.1 Compliance**: Contrast ratios between text elements and glass backgrounds are kept at a minimum of `4.5:1`.
- **Keyboard Navigation**: Interactive lists, dropdown elements, and menus are fully navigable using `Tab` and arrow keys.
- **Screen Reader Mapping**: Dynamic notifications use `aria-live="polite"` elements to communicate details without interrupting the user.
