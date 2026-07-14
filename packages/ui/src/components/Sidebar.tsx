"use client";

import React, { useState } from "react";
import { motion } from "framer-motion";
import { ChevronLeft, ChevronRight, LogOut } from "lucide-react";
import { twMerge } from "tailwind-merge";
import { useTranslation } from "./LocalizationContext";

export interface SidebarItem {
  label: string;
  icon: React.ComponentType<{ className?: string }>;
  href: string;
}

interface SidebarProps {
  items: SidebarItem[];
  activeHref: string;
  onNavigate: (href: string) => void;
  userRole?: string;
  onLogout?: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  items,
  activeHref,
  onNavigate,
  userRole = "Citizen",
  onLogout,
}) => {
  const [isCollapsed, setIsCollapsed] = useState(false);
  const { t } = useTranslation();

  return (
    <motion.div
      animate={{ width: isCollapsed ? 72 : 256 }}
      transition={{ duration: 0.3, ease: "easeInOut" }}
      className="h-screen bg-background-dark border-r border-white/10 flex flex-col justify-between p-4 z-40 relative flex-shrink-0"
    >
      {/* Top Header */}
      <div>
        <div className="flex items-center justify-between mb-8">
          {!isCollapsed && (
            <motion.h1
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="text-xl font-bold tracking-wider bg-gradient-to-r from-primary-light to-accent-light bg-clip-text text-transparent"
            >
              LOKNET
            </motion.h1>
          )}
          {isCollapsed && (
            <span className="w-8 h-8 rounded-lg bg-primary/20 border border-primary/40 flex items-center justify-center font-bold text-primary text-sm">
              L
            </span>
          )}
          <button
            onClick={() => setIsCollapsed(!isCollapsed)}
            className="text-neutral-light hover:text-white transition-colors p-1.5 rounded-lg bg-white/5 border border-white/10"
          >
            {isCollapsed ? (
              <ChevronRight className="w-4 h-4" />
            ) : (
              <ChevronLeft className="w-4 h-4" />
            )}
          </button>
        </div>

        {/* Navigation Items */}
        <nav className="space-y-1">
          {items.map((item) => {
            const Icon = item.icon;
            const isActive = activeHref === item.href;

            return (
              <button
                key={item.href}
                onClick={() => onNavigate(item.href)}
                className={twMerge(
                  "w-full flex items-center p-3 rounded-xl transition-all duration-200 group text-sm font-medium",
                  isActive
                    ? "bg-primary/20 text-primary-light border-l-4 border-primary"
                    : "text-neutral-light hover:text-white hover:bg-white/5",
                )}
              >
                <Icon
                  className={twMerge(
                    "w-5 h-5 flex-shrink-0",
                    isActive ? "text-primary-light" : "text-neutral/70 group-hover:text-white",
                  )}
                />
                {!isCollapsed && (
                  <motion.span
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    className="ml-3 truncate"
                  >
                    {t(item.label as any)}
                  </motion.span>
                )}
              </button>
            );
          })}
        </nav>
      </div>

      {/* User Info Foot */}
      <div className="border-t border-white/10 pt-4">
        <div className="flex items-center space-x-3 mb-3">
          <div className="w-9 h-9 rounded-full bg-accent/20 border border-accent/40 flex items-center justify-center font-bold text-accent text-sm flex-shrink-0">
            {userRole.charAt(0)}
          </div>
          {!isCollapsed && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="flex flex-col truncate"
            >
              <span className="text-xs text-neutral/50 font-semibold uppercase tracking-wider">
                Role
              </span>
              <span className="text-sm font-semibold text-white/95 truncate">{userRole}</span>
            </motion.div>
          )}
        </div>
        {onLogout && (
          <button
            onClick={onLogout}
            className="w-full flex items-center p-2.5 rounded-lg text-red-400 hover:text-red-300 hover:bg-red-500/10 transition-colors text-xs font-medium"
          >
            <LogOut className="w-4 h-4 flex-shrink-0" />
            {!isCollapsed && <span className="ml-2">Sign Out</span>}
          </button>
        )}
      </div>
    </motion.div>
  );
};
