"use client";

import React, { InputHTMLAttributes, SelectHTMLAttributes } from "react";
import { motion } from "framer-motion";
import { clsx } from "clsx";
import { twMerge } from "tailwind-merge";

// Form Label
export const Label: React.FC<React.LabelHTMLAttributes<HTMLLabelElement>> = ({
  className,
  children,
  ...props
}) => (
  <label
    className={twMerge("text-xs font-semibold text-neutral-light/80 mb-1.5 block", className)}
    {...props}
  >
    {children}
  </label>
);

// Standard Input Field
export interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string;
}

export const Input = React.forwardRef<HTMLInputElement, InputProps>(
  ({ className, type = "text", label, ...props }, ref) => {
    return (
      <div className="w-full flex flex-col mb-4">
        {label && <Label>{label}</Label>}
        <input
          ref={ref}
          type={type}
          className={twMerge(
            clsx(
              "w-full bg-surface-dark/40 border border-white/10 rounded-xl px-4 py-2.5 text-sm text-white placeholder-neutral/50 focus:outline-none focus:border-primary/60 focus:ring-1 focus:ring-primary/60 transition-all"
            ),
            className
          )}
          {...props}
        />
      </div>
    );
  }
);
Input.displayName = "Input";

// Select Dropdown
export interface SelectProps extends SelectHTMLAttributes<HTMLSelectElement> {
  label?: string;
  options: { label: string; value: string }[];
}

export const Select = React.forwardRef<HTMLSelectElement, SelectProps>(
  ({ className, label, options, ...props }, ref) => {
    return (
      <div className="w-full flex flex-col mb-4">
        {label && <Label>{label}</Label>}
        <select
          ref={ref}
          className={twMerge(
            clsx(
              "w-full bg-surface-dark/40 border border-white/10 rounded-xl px-4 py-2.5 text-sm text-white/90 focus:outline-none focus:border-primary/60 focus:ring-1 focus:ring-primary/60 transition-all appearance-none cursor-pointer"
            ),
            className
          )}
          {...props}
        >
          {options.map((opt) => (
            <option key={opt.value} value={opt.value} className="bg-surface-dark text-white">
              {opt.label}
            </option>
          ))}
        </select>
      </div>
    );
  }
);
Select.displayName = "Select";

// Animated Toggle Switch
interface SwitchProps {
  checked: boolean;
  onChange: (checked: boolean) => void;
  label?: string;
}

export const Switch: React.FC<SwitchProps> = ({ checked, onChange, label }) => {
  return (
    <div className="flex items-center space-x-3 mb-4">
      <div
        onClick={() => onChange(!checked)}
        className={twMerge(
          "w-12 h-6 flex items-center rounded-full p-1 cursor-pointer transition-colors duration-300",
          checked ? "bg-accent" : "bg-neutral-muted"
        )}
      >
        <motion.div
          layout
          className="bg-white w-4 h-4 rounded-full shadow-md"
          transition={{ type: "spring", stiffness: 700, damping: 30 }}
          animate={{ x: checked ? 24 : 0 }}
        />
      </div>
      {label && <span className="text-sm text-neutral-light">{label}</span>}
    </div>
  );
};
