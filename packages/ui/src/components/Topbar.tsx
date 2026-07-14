"use client";

import React, { useState } from "react";
import { Search, Bell, Globe, User, ShieldAlert } from "lucide-react";
import { useTranslation } from "./LocalizationContext";

interface TopbarProps {
  userName: string;
  notificationsCount?: number;
  onSearch?: (query: string) => void;
  onProfileClick?: () => void;
}

export const Topbar: React.FC<TopbarProps> = ({
  userName,
  notificationsCount = 0,
  onSearch,
  onProfileClick,
}) => {
  const { locale, setLocale, t } = useTranslation();
  const [searchVal, setSearchVal] = useState("");
  const [showNotifications, setShowNotifications] = useState(false);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (onSearch) onSearch(searchVal);
  };

  return (
    <header className="w-full h-16 border-b border-white/10 bg-background-dark/80 backdrop-blur-md flex items-center justify-between px-6 z-30 sticky top-0">
      {/* Search Bar */}
      <form onSubmit={handleSearchSubmit} className="relative w-full max-w-md hidden md:block">
        <span className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-neutral/50">
          <Search className="w-4 h-4" />
        </span>
        <input
          type="text"
          value={searchVal}
          onChange={(e) => setSearchVal(e.target.value)}
          placeholder={t("search")}
          className="w-full pl-10 pr-4 py-2 bg-surface-dark/40 border border-white/10 rounded-full text-xs text-white placeholder-neutral/50 focus:outline-none focus:border-primary/60 focus:ring-1 focus:ring-primary/60 transition-all"
        />
      </form>

      {/* Right Side Actions */}
      <div className="flex items-center space-x-4 ml-auto">
        {/* Localization Switcher */}
        <button
          onClick={() => setLocale(locale === "en" ? "hi" : "en")}
          className="flex items-center space-x-1.5 px-3 py-1.5 rounded-lg bg-white/5 border border-white/10 text-xs text-neutral-light hover:text-white transition-colors"
        >
          <Globe className="w-3.5 h-3.5" />
          <span>{locale === "en" ? "EN" : "हिं"}</span>
        </button>

        {/* Real-time Notifications Bell */}
        <div className="relative">
          <button
            onClick={() => setShowNotifications(!showNotifications)}
            className="p-2 rounded-full hover:bg-white/5 text-neutral-light hover:text-white transition-all relative border border-white/10 bg-white/5"
            aria-label="Toggle notifications"
          >
            <Bell className="w-4 h-4" />
            {notificationsCount > 0 && (
              <span className="absolute top-0.5 right-0.5 w-2.5 h-2.5 bg-red-500 rounded-full border border-background-dark animate-pulse" />
            )}
          </button>

          {/* Simple Dropdown list mock */}
          {showNotifications && (
            <div className="absolute right-0 mt-3 w-80 glass-panel rounded-xl p-3 z-50">
              <h3 className="text-xs font-semibold text-white/90 border-b border-white/10 pb-2 mb-2 flex items-center">
                <ShieldAlert className="w-4 h-4 text-primary-light mr-1.5" />
                {t("notifications")}
              </h3>
              <div className="space-y-2 max-h-60 overflow-y-auto">
                {notificationsCount > 0 ? (
                  <div className="p-2 bg-white/5 border border-white/5 rounded-lg">
                    <span className="text-xs font-semibold text-white block">Flood Alert Issued</span>
                    <span className="text-[11px] text-neutral/80 block mt-0.5">Heavy rainfall expected within zone 4. Stay clear.</span>
                  </div>
                ) : (
                  <span className="text-xs text-neutral/50 block text-center py-4">No new notifications.</span>
                )}
              </div>
            </div>
          )}
        </div>

        {/* User Account trigger */}
        <button
          onClick={onProfileClick}
          className="flex items-center space-x-2 bg-gradient-to-r from-primary/10 to-accent/10 border border-white/10 px-3 py-1.5 rounded-full hover:border-primary/50 transition-colors"
        >
          <div className="w-6 h-6 rounded-full bg-primary/20 flex items-center justify-center text-primary text-xs font-bold">
            <User className="w-3.5 h-3.5" />
          </div>
          <span className="text-xs text-white font-medium hidden sm:inline">{userName}</span>
        </button>
      </div>
    </header>
  );
};
