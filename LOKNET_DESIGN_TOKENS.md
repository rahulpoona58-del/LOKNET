# Design Token System Specification - LOKNET

## Enterprise Design Tokens, Theme Systems & Visual Foundations

---

## 1. Executive Summary

LOKNET’s design language is constructed on a systematic, deterministic **Design Token System** to ensure visual consistency, accessibility compliance (WCAG 2.1 AA/AAA), and fluid motion behaviors. This document serves as the single source of truth for all layout, color, typography, radius, elevation, and animation metrics across LOKNET front-ends.

---

## 2. CSS Custom Properties (Variables)

Tokens are exposed as CSS custom variables at the root of the global stylesheets:

### A. Theme-Independent Tokens (Spacing, Radius, Transitions)

```css
:root {
  /* Spacing Scale (4px/8px Grid) */
  --space-1: 0.25rem; /* 4px */
  --space-2: 0.5rem; /* 8px */
  --space-3: 0.75rem; /* 12px */
  --space-4: 1rem; /* 16px */
  --space-6: 1.5rem; /* 24px */
  --space-8: 2rem; /* 32px */
  --space-12: 3rem; /* 48px */
  --space-16: 4rem; /* 64px */

  /* Border Radii */
  --radius-xs: 0.25rem; /* 4px */
  --radius-sm: 0.375rem; /* 6px */
  --radius-md: 0.5rem; /* 8px */
  --radius-lg: 0.75rem; /* 12px */
  --radius-xl: 1rem; /* 16px */
  --radius-full: 9999px;

  /* Transitions & Motion */
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-out: cubic-bezier(0, 0, 0.2, 1);
  --transition-fast: 150ms var(--ease-in-out);
  --transition-normal: 250ms var(--ease-in-out);
  --transition-slow: 350ms var(--ease-in-out);
}
```

### B. Light Theme Palette (`:root` Default)

```css
:root {
  --primary: 217.2 91.2% 59.8%;
  --primary-foreground: 222.2 47.4% 11.2%;

  --background: 0 0% 100%;
  --foreground: 222.2 84% 4.9%;

  --card: 0 0% 98%;
  --card-foreground: 222.2 84% 4.9%;

  --border: 214.3 31.8% 91.4%;
  --input: 214.3 31.8% 89%;

  --accent: 142.1 70.6% 45.3%;
  --accent-foreground: 144 100% 98%;

  --destructive: 0 84.2% 60.2%;
  --destructive-foreground: 0 0% 98%;

  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1);
}
```

### C. Dark Theme Palette (`.dark` Selector)

```css
.dark {
  --primary: 217.2 91.2% 59.8%;
  --primary-foreground: 222.2 47.4% 11.2%;

  --background: 222.2 84% 4.9%;
  --foreground: 210 40% 98%;

  --card: 222.2 84% 8%;
  --card-foreground: 210 40% 98%;

  --border: 217.2 32.6% 17.5%;
  --input: 217.2 32.6% 15%;

  --accent: 142.1 70.6% 45.3%;
  --accent-foreground: 144 100% 98%;

  --destructive: 0 62.8% 30.6%;
  --destructive-foreground: 210 40% 98%;

  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.5);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -2px rgba(0, 0, 0, 0.3);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.4), 0 4px 6px -4px rgba(0, 0, 0, 0.4);
}
```

---

## 3. Tailwind Configuration Map (`tailwind.config.js`)

Integrates the CSS properties into Tailwind utility mapping:

```javascript
module.exports = {
  darkMode: ["class"],
  content: ["./apps/**/*.{ts,tsx}", "./packages/ui/**/*.{ts,tsx}"],
  theme: {
    screens: {
      sm: "640px",
      md: "768px",
      lg: "1024px",
      xl: "1280px",
      "2xl": "1536px",
    },
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
      },
      borderRadius: {
        xs: "var(--radius-xs)",
        sm: "var(--radius-sm)",
        md: "var(--radius-md)",
        lg: "var(--radius-lg)",
        xl: "var(--radius-xl)",
      },
      spacing: {
        1: "var(--space-1)",
        2: "var(--space-2)",
        3: "var(--space-3)",
        4: "var(--space-4)",
        6: "var(--space-6)",
        8: "var(--space-8)",
        12: "var(--space-12)",
        16: "var(--space-16)",
      },
      fontFamily: {
        sans: ["Inter", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"],
      },
      boxShadow: {
        sm: "var(--shadow-sm)",
        md: "var(--shadow-md)",
        lg: "var(--shadow-lg)",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};
```

---

## 4. Typography Scale

1. **Heading 1**: `2.25rem` (36px), Line-height: `2.5rem` (40px), Bold (700)
2. **Heading 2**: `1.875rem` (30px), Line-height: `2.25rem` (36px), SemiBold (600)
3. **Heading 3**: `1.5rem` (24px), Line-height: `2rem` (32px), Medium (500)
4. **Body Text**: `1rem` (16px), Line-height: `1.5rem` (24px), Regular (400)
5. **Caption/Muted**: `0.875rem` (14px), Line-height: `1.25rem` (20px), Light (300)
6. **Code Snippets**: `0.875rem` (14px), Line-height: `1.25rem` (20px), Regular (Mono)

---

## 5. Motion & Micro-Animations

- **Page Transitions**: Framer-motion layout gates:
  ```typescript
  export const pageTransition = {
    initial: { opacity: 0, y: 10 },
    animate: { opacity: 1, y: 0 },
    exit: { opacity: 0, y: -10 },
    transition: { duration: 0.25, ease: "easeInOut" },
  };
  ```
- **Hover Micro-Animations**: Interactivity scaling:
  ```typescript
  export const buttonHover = {
    scale: 1.02,
    y: -1,
    transition: { duration: 0.15, ease: "easeOut" },
  };
  ```

---

## 6. Accessibility & Contrast (WCAG 2.1 AA/AAA)

- **Contrast Ratios**: Every color combination is verified programmatically. All user interface text matches or exceeds a minimum color contrast of `4.5:1` against container backgrounds.
- **Focus Indicators**: Active elements must display a `2px` dotted outline using the `var(--primary)` accent color for key-nav accessibility.
