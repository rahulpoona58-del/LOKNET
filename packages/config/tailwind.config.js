/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "../../apps/**/*.{js,ts,jsx,tsx}",
    "../../packages/ui/src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        background: {
          dark: "#020617", // Deep high-contrast Slate black
          light: "#f8fafc", // Clean soft slate white
        },
        surface: {
          dark: "#0f172a", // Dark slate background surface
          light: "#ffffff",
          glass: "rgba(15, 23, 42, 0.45)", // Semi-transparent glass base
        },
        primary: {
          DEFAULT: "#3b82f6", // Professional Blue (Sky)
          light: "#60a5fa",
          dark: "#1d4ed8",
        },
        accent: {
          DEFAULT: "#10b981", // Emerald (Mint)
          light: "#34d399",
          dark: "#047857",
        },
        neutral: {
          DEFAULT: "#64748b",
          dark: "#0f172a",
          light: "#cbd5e1",
          muted: "#475569",
        },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
      },
      backdropBlur: {
        xs: "2px",
      },
      borderWidth: {
        glass: "1px",
      },
      borderColor: {
        glass: {
          dark: "rgba(255, 255, 255, 0.08)",
          light: "rgba(0, 0, 0, 0.06)",
        },
      },
      boxShadow: {
        glass: "0 8px 32px 0 rgba(0, 0, 0, 0.37)",
        "glass-sm": "0 4px 16px 0 rgba(0, 0, 0, 0.2)",
      },
    },
  },
  plugins: [],
};
