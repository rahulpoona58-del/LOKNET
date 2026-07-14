import React from "react";
import "@loknet/ui/src/styles.css";
import { LocalizationProvider } from "@loknet/ui";

export const metadata = {
  title: "LOKNET - Open Data & Developer Portal",
  description: "Access smart city open datasets and integrate with public APIs.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark bg-background-dark text-white">
      <body className="antialiased min-h-screen">
        <LocalizationProvider>
          {children}
        </LocalizationProvider>
      </body>
    </html>
  );
}
