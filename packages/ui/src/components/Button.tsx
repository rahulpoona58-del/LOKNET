"use client";

import React, { ButtonHTMLAttributes } from "react";
import { motion } from "framer-motion";
import { clsx } from "clsx";
import { twMerge } from "tailwind-merge";

export interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "filled" | "tonal" | "glass" | "text" | "outline" | "ghost";
  size?: "sm" | "md" | "lg";
}

export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = "filled", size = "md", children, ...props }, ref) => {
    const baseStyles =
      "inline-flex items-center justify-center font-medium rounded-xl transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary disabled:opacity-50 disabled:pointer-events-none";

    const variants = {
      filled: "bg-primary text-white hover:bg-primary-dark",
      tonal:
        "bg-surface-dark text-neutral-light hover:bg-neutral-muted border border-neutral-muted",
      glass: "glass-panel text-white hover:bg-white/10 border border-white/10 shadow-glass-sm",
      text: "text-neutral-light hover:bg-white/5",
      outline: "border border-white/10 text-neutral-light hover:bg-white/5 hover:text-white",
      ghost: "text-neutral-light hover:bg-white/5 hover:text-white",
    };

    const sizes = {
      sm: "px-3 py-1.5 text-xs",
      md: "px-4 py-2 text-sm",
      lg: "px-6 py-3 text-base",
    };

    return (
      <motion.button
        ref={ref}
        whileTap={{ scale: 0.97 }}
        whileHover={{ scale: 1.01 }}
        className={twMerge(clsx(baseStyles, variants[variant], sizes[size], className))}
        {...(props as any)}
      >
        {children}
      </motion.button>
    );
  },
);

Button.displayName = "Button";
