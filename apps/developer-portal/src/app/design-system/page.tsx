"use client";

import React, { useState } from "react";
import { Button, Card, Input, Select, Switch, Table, Dialog, ChartSkeleton } from "@loknet/ui";
import { Palette, Type, Grid, Copy, Check } from "lucide-react";

export default function DesignSystemPage() {
  const [activeTab, setActiveTab] = useState("colors");
  const [switchVal, setSwitchVal] = useState(true);
  const [modalOpen, setModalOpen] = useState(false);
  const [copiedToken, setCopiedToken] = useState("");

  const copyToClipboard = (token: string) => {
    navigator.clipboard.writeText(token);
    setCopiedToken(token);
    setTimeout(() => setCopiedToken(""), 2000);
  };

  const colors = [
    {
      name: "Background Dark",
      value: "#020617",
      token: "--background-dark",
      role: "Main dark layout fill",
    },
    {
      name: "Surface Dark",
      value: "#0f172a",
      token: "--surface-dark",
      role: "Panels, sidebar, and container background",
    },
    {
      name: "Primary Blue",
      value: "#3b82f6",
      token: "--primary",
      role: "Primary accent, links, buttons",
    },
    {
      name: "Primary Light",
      value: "#60a5fa",
      token: "--primary-light",
      role: "Hover and focus states",
    },
    {
      name: "Accent Emerald",
      value: "#10b981",
      token: "--accent",
      role: "Status indicators, success triggers",
    },
    { name: "Neutral Slate", value: "#64748b", token: "--neutral", role: "Primary text, labels" },
    {
      name: "Neutral Light",
      value: "#cbd5e1",
      token: "--neutral-light",
      role: "High contrast metadata text",
    },
  ];

  return (
    <div className="min-h-screen bg-background-dark text-white p-6 max-w-6xl mx-auto space-y-8 font-sans">
      {/* Header */}
      <div className="border-b border-white/10 pb-6">
        <span className="text-xs font-bold uppercase tracking-widest text-primary-light bg-primary/10 border border-primary/20 px-2.5 py-1 rounded-full">
          Platform Architecture
        </span>
        <h1 className="text-3xl font-extrabold tracking-tight mt-3 bg-gradient-to-r from-primary-light to-accent-light bg-clip-text text-transparent">
          LOKNET Design System Core
        </h1>
        <p className="text-xs text-neutral/60 mt-1">
          Visual foundations, interactive tokens, and reusable components mapping to WCAG 2.1 AA/AAA
          accessibility.
        </p>
      </div>

      {/* Tabs */}
      <div className="flex border-b border-white/5 pb-2 gap-4">
        {[
          { id: "colors", label: "Colors & Palette", icon: Palette },
          { id: "typography", label: "Typography & Hierarchy", icon: Type },
          { id: "components", label: "Component Libraries", icon: Grid },
        ].map((tab) => {
          const Icon = tab.icon;
          return (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex items-center space-x-2 text-xs px-4 py-2 rounded-xl transition ${
                activeTab === tab.id
                  ? "bg-primary/20 text-primary-light font-bold border border-primary/30"
                  : "text-neutral/60 hover:text-white hover:bg-white/5"
              }`}
            >
              <Icon className="w-3.5 h-3.5" />
              <span>{tab.label}</span>
            </button>
          );
        })}
      </div>

      {/* Tab Contents */}
      <main className="py-2">
        {/* Colors Tab */}
        {activeTab === "colors" && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {colors.map((color, index) => (
                <Card key={index} hoverable className="flex flex-col space-y-4">
                  <div
                    className="w-full h-24 rounded-lg border border-white/10"
                    style={{ backgroundColor: color.value }}
                  />
                  <div>
                    <h3 className="text-sm font-bold text-white">{color.name}</h3>
                    <p className="text-[11px] text-neutral/50 mt-1">{color.role}</p>
                  </div>
                  <div className="flex items-center justify-between bg-black/40 px-3 py-2 rounded-lg border border-white/5">
                    <code className="text-[10px] text-primary-light font-mono">{color.token}</code>
                    <button
                      onClick={() => copyToClipboard(color.token)}
                      className="text-neutral/50 hover:text-white transition"
                    >
                      {copiedToken === color.token ? (
                        <Check className="w-3.5 h-3.5 text-accent" />
                      ) : (
                        <Copy className="w-3.5 h-3.5" />
                      )}
                    </button>
                  </div>
                </Card>
              ))}
            </div>
          </div>
        )}

        {/* Typography Tab */}
        {activeTab === "typography" && (
          <Card hoverable={false} className="space-y-6">
            <div className="border-b border-white/5 pb-4">
              <h2 className="text-base font-bold text-white">Typography Scales</h2>
              <p className="text-[11px] text-neutral/60">
                Using standard high-legibility Inter and system UI sans-serif fonts.
              </p>
            </div>

            <div className="space-y-6">
              {[
                {
                  label: "Heading 1 (Hero / Brand)",
                  style: "text-3xl font-extrabold tracking-tight",
                  size: "30px / 1.875rem",
                  weight: "ExtraBold (800)",
                },
                {
                  label: "Heading 2 (Section Title)",
                  style: "text-xl font-bold text-white",
                  size: "20px / 1.25rem",
                  weight: "Bold (700)",
                },
                {
                  label: "Heading 3 (Card Titles)",
                  style: "text-sm font-bold text-white/95",
                  size: "14px / 0.875rem",
                  weight: "Medium (500)",
                },
                {
                  label: "Body Text (Content block)",
                  style: "text-xs text-neutral-light/80 leading-relaxed",
                  size: "12px / 0.75rem",
                  weight: "Regular (400)",
                },
                {
                  label: "Metadata & Caption (Muted)",
                  style: "text-[10px] text-neutral/50 tracking-wider font-semibold",
                  size: "10px / 0.625rem",
                  weight: "Light (300)",
                },
              ].map((typeRule, idx) => (
                <div
                  key={idx}
                  className="flex flex-col md:flex-row md:items-center justify-between border-b border-white/5 pb-4 gap-2"
                >
                  <div className="max-w-md">
                    <span className="text-[10px] text-primary-light font-mono block mb-1">
                      {typeRule.size} — {typeRule.weight}
                    </span>
                    <span className={typeRule.style}>{typeRule.label}</span>
                  </div>
                  <div className="bg-black/30 px-3 py-1.5 rounded-lg border border-white/5 self-start md:self-auto">
                    <code className="text-[10px] text-neutral/50 font-mono">
                      className="{typeRule.style}"
                    </code>
                  </div>
                </div>
              ))}
            </div>
          </Card>
        )}

        {/* Components Tab */}
        {activeTab === "components" && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Cards and Buttons */}
            <div className="space-y-6">
              <Card hoverable={false} className="space-y-4">
                <h3 className="text-sm font-bold text-white border-b border-white/5 pb-2">
                  Button Library
                </h3>
                <div className="flex flex-wrap gap-3">
                  <Button variant="filled">Filled (Primary)</Button>
                  <Button variant="tonal">Tonal (Neutral)</Button>
                  <Button variant="glass">Glassmorphism</Button>
                  <Button variant="outline">Outline</Button>
                  <Button variant="ghost">Ghost (Flat)</Button>
                </div>
                <div className="flex flex-wrap gap-3 items-center">
                  <Button variant="filled" size="sm">
                    Small Size
                  </Button>
                  <Button variant="filled" size="md">
                    Medium Size
                  </Button>
                  <Button variant="filled" size="lg">
                    Large Size
                  </Button>
                </div>
              </Card>

              <Card hoverable={false} className="space-y-4">
                <h3 className="text-sm font-bold text-white border-b border-white/5 pb-2">
                  Card Variants
                </h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <Card hoverable={false} className="border border-white/5">
                    <span className="text-xs font-semibold block text-white">Default Card</span>
                    <span className="text-[11px] text-neutral/50 block mt-1">
                      Non-hoverable static card container.
                    </span>
                  </Card>
                  <Card hoverable glow className="border border-white/5">
                    <span className="text-xs font-semibold block text-white">Glow & Hover</span>
                    <span className="text-[11px] text-neutral/50 block mt-1">
                      Interactive hover translation and glow wrapper.
                    </span>
                  </Card>
                </div>
              </Card>

              <Card hoverable={false} className="space-y-4">
                <h3 className="text-sm font-bold text-white border-b border-white/5 pb-2">
                  Forms & Inputs
                </h3>
                <Input label="Standard Text Input" placeholder="Type text here..." />
                <Select
                  label="Dropdown Select Options"
                  options={[
                    { label: "Option One", value: "one" },
                    { label: "Option Two", value: "two" },
                  ]}
                />
                <Switch
                  checked={switchVal}
                  onChange={setSwitchVal}
                  label="Interactive Switch Indicator"
                />
              </Card>
            </div>

            {/* Tables and Charts */}
            <div className="space-y-6">
              <Card hoverable={false} className="space-y-4">
                <h3 className="text-sm font-bold text-white border-b border-white/5 pb-2">
                  Tables & Headers
                </h3>
                <Table
                  data={[
                    { id: 1, name: "Database Service", status: "HEALTHY", traffic: "1.2k req/s" },
                    { id: 2, name: "GIS Spatial Engine", status: "HEALTHY", traffic: "450 req/s" },
                  ]}
                  columns={[
                    {
                      header: "Service Node",
                      accessor: (row: any) => row.name,
                      className: "font-semibold",
                    },
                    { header: "Rate", accessor: (row: any) => row.traffic },
                    {
                      header: "Status",
                      accessor: (row: any) => (
                        <span className="text-accent text-[11px] font-bold">{row.status}</span>
                      ),
                    },
                  ]}
                />
              </Card>

              <Card hoverable={false} className="space-y-4">
                <h3 className="text-sm font-bold text-white border-b border-white/5 pb-2">
                  Charts & Telemetry
                </h3>
                <div className="h-56">
                  <ChartSkeleton title="Platform Query Rate (Requests/sec)" type="bar" />
                </div>
              </Card>

              <Card hoverable={false} className="space-y-4">
                <h3 className="text-sm font-bold text-white border-b border-white/5 pb-2">
                  Overlay Dialogs
                </h3>
                <Button variant="filled" onClick={() => setModalOpen(true)}>
                  Trigger Dialog Modal
                </Button>
                <Dialog
                  isOpen={modalOpen}
                  onClose={() => setModalOpen(false)}
                  title="Design System Dialog Verification"
                >
                  <p className="text-xs text-neutral/80 py-4">
                    Dialog rendering conforms to standard overlay metrics, clean border separations,
                    and close triggers.
                  </p>
                </Dialog>
              </Card>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
