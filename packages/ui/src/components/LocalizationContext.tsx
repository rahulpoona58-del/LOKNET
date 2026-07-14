"use client";

import React, { createContext, useContext, useState, ReactNode } from "react";

type Locale = "en" | "hi";

const translations = {
  en: {
    dashboard: "Dashboard",
    transparency: "Transparency",
    citizenPortal: "Citizen Portal",
    adminPortal: "Admin Portal",
    analytics: "Analytics",
    projects: "Public Projects",
    budgets: "Budget Transparency",
    promises: "Public Promises",
    complaints: "Citizen Complaints",
    evidence: "Evidence",
    twin: "Digital Twin",
    settings: "Settings",
    profile: "Profile",
    notifications: "Notifications",
    search: "Search...",
    announcements: "Announcements",
    reportedBy: "Reported by",
    resolved: "Resolved",
    pending: "Pending",
    active: "Active",
    submit: "Submit",
    language: "Language",
    visualDensity: "Visual Density",
  },
  hi: {
    dashboard: "डैशबोर्ड",
    transparency: "पारदर्शिता",
    citizenPortal: "नागरिक पोर्टल",
    adminPortal: "प्रशासन पोर्टल",
    analytics: "विश्लेषण",
    projects: "सरकारी परियोजनाएं",
    budgets: "बजट पारदर्शिता",
    promises: "सार्वजनिक घोषणाएं",
    complaints: "नागरिक शिकायतें",
    evidence: "प्रमाण/साक्ष्य",
    twin: "डिजिटल ट्विन",
    settings: "सेटिंग्स",
    profile: "प्रोफ़ाइल",
    notifications: "सूचनाएं",
    search: "खोजें...",
    announcements: "घोषणाएं",
    reportedBy: "द्वारा रिपोर्ट की गई",
    resolved: "समाधान किया गया",
    pending: "लंबित",
    active: "सक्रिय",
    submit: "जमा करें",
    language: "भाषा",
    visualDensity: "दृश्य घनत्व",
  },
};

interface LocalizationContextProps {
  locale: Locale;
  setLocale: (locale: Locale) => void;
  t: (key: keyof typeof translations.en) => string;
}

const LocalizationContext = createContext<LocalizationContextProps | undefined>(undefined);

export const LocalizationProvider = ({ children }: { children: ReactNode }) => {
  const [locale, setLocale] = useState<Locale>("en");

  const t = (key: keyof typeof translations.en) => {
    return translations[locale][key] || translations.en[key] || String(key);
  };

  return (
    <LocalizationContext.Provider value={{ locale, setLocale, t }}>
      {children}
    </LocalizationContext.Provider>
  );
};

export const useTranslation = () => {
  const context = useContext(LocalizationContext);
  if (!context) {
    throw new Error("useTranslation must be used within a LocalizationProvider");
  }
  return context;
};
