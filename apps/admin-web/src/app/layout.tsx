import React from "react";
import "@loknet/ui/src/styles.css";
import { LocalizationProvider } from "@loknet/ui";

export const metadata = {
  title: "LOKNET - Enterprise Admin Portal",
  description: "Administrative oversight, roles configurator, audit logs, and microservice checks.",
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
