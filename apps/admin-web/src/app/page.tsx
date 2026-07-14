"use client";

import React, { useState } from "react";
import {
  LayoutDashboard,
  Users,
  Activity,
  Settings,
  AlertOctagon,
  CheckCircle,
  FileSpreadsheet,
} from "lucide-react";
import {
  Sidebar,
  SidebarItem,
  Topbar,
  Card,
  Button,
  Select,
  Table,
  Dialog,
  ChartSkeleton,
  Switch,
} from "@loknet/ui";

// Mock User dataset matching postgres seeds
const mockUsers = [
  { id: "u1", fullName: "LOKNET Administrator", email: "admin@loknet.gov", role: "ADMINISTRATOR", status: "VERIFIED" },
  { id: "u2", fullName: "Rahul Kumar", email: "citizen.rahul@loknet.net", role: "CITIZEN", status: "VERIFIED" },
  { id: "u3", fullName: "BBMP Executive Engineer", email: "bbmp.officer@bengaluru.gov", role: "GOVERNMENT_DEPARTMENT", status: "VERIFIED" },
  { id: "u4", fullName: "Save Bengaluru NGO", email: "ngo.active@loknet.org", role: "NGO", status: "VERIFIED" },
  { id: "u5", fullName: "IISc Environment Team", email: "iisc.research@edu.in", role: "RESEARCHER", status: "VERIFIED" },
];

// Mock Audit Logs
const mockAuditLogs = [
  { id: 1, timestamp: "2026-07-10 22:05", email: "admin@loknet.gov", action: "UPDATE_PROJECT", target: "projects", ip: "192.168.1.5" },
  { id: 2, timestamp: "2026-07-10 21:30", email: "citizen.rahul@loknet.net", action: "INSERT_COMPLAINT", target: "complaints", ip: "192.168.1.12" },
  { id: 3, timestamp: "2026-07-10 20:15", email: "bbmp.officer@bengaluru.gov", action: "INSERT_EVIDENCE", target: "official_evidence", ip: "10.0.4.15" },
];

export default function AdminPortalPage() {
  const [activeTab, setActiveTab] = useState("/dashboard");

  const navItems: SidebarItem[] = [
    { label: "dashboard", icon: LayoutDashboard, href: "/dashboard" },
    { label: "profile", icon: Users, href: "/users" }, // maps to users management
    { label: "analytics", icon: FileSpreadsheet, href: "/audit" }, // maps to audit log
    { label: "twin", icon: Activity, href: "/monitoring" }, // maps to service monitoring
    { label: "settings", icon: Settings, href: "/settings" },
  ];

  // User edit state
  const [editingUser, setEditingUser] = useState<typeof mockUsers[0] | null>(null);
  const [selectedRole, setSelectedRole] = useState("CITIZEN");

  const handleSaveRole = () => {
    if (editingUser) {
      editingUser.role = selectedRole;
      setEditingUser(null);
    }
  };

  return (
    <div className="flex w-screen h-screen overflow-hidden bg-background-dark text-white font-sans">
      {/* 1. Sidebar */}
      <Sidebar
        items={navItems}
        activeHref={activeTab}
        onNavigate={(href) => setActiveTab(href)}
        userRole="Administrator"
      />

      {/* 2. Main Portal */}
      <div className="flex-1 flex flex-col overflow-y-auto min-w-0">
        <Topbar userName="Admin Controller" notificationsCount={0} />

        <main className="p-6 max-w-7xl w-full mx-auto space-y-6">
          {/* TAB 1: SYSTEM CONTROLLER DASHBOARD */}
          {activeTab === "/dashboard" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                <Card glow hoverable className="flex items-center space-x-4">
                  <div className="p-3 bg-primary/20 border border-primary/40 rounded-xl text-primary-light">
                    <Users className="w-6 h-6" />
                  </div>
                  <div>
                    <span className="text-xs text-neutral/60 font-semibold block uppercase">Total Registered</span>
                    <span className="text-xl font-bold text-white">41,250 Citizens</span>
                  </div>
                </Card>

                <Card glow hoverable className="flex items-center space-x-4">
                  <div className="p-3 bg-accent/20 border border-accent/40 rounded-xl text-accent-light">
                    <CheckCircle className="w-6 h-6" />
                  </div>
                  <div>
                    <span className="text-xs text-neutral/60 font-semibold block uppercase">System Uptime</span>
                    <span className="text-xl font-bold text-white">99.998% Active</span>
                  </div>
                </Card>

                <Card glow hoverable className="flex items-center space-x-4">
                  <div className="p-3 bg-amber-500/20 border border-amber-500/40 rounded-xl text-amber-400">
                    <Activity className="w-6 h-6" />
                  </div>
                  <div>
                    <span className="text-xs text-neutral/60 font-semibold block uppercase">Gateway Latency</span>
                    <span className="text-xl font-bold text-white">42ms Average</span>
                  </div>
                </Card>

                <Card glow hoverable className="flex items-center space-x-4">
                  <div className="p-3 bg-red-500/20 border border-red-500/40 rounded-xl text-red-400">
                    <AlertOctagon className="w-6 h-6" />
                  </div>
                  <div>
                    <span className="text-xs text-neutral/60 font-semibold block uppercase">Critical Alerts</span>
                    <span className="text-xl font-bold text-white">1 Pipe Leak</span>
                  </div>
                </Card>
              </div>

              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <ChartSkeleton
                  title="Gateway Query Traffic Rate (Requests per second)"
                  type="bar"
                  metrics={[{ label: "Average load", value: "1,250 RPS", change: "+4% vs last hour", trend: "up" }]}
                />
                <ChartSkeleton
                  title="Citizen issue resolution speed (Hours)"
                  type="line"
                  metrics={[{ label: "MTTR", value: "3.4 Hours", change: "Decreasing", trend: "down" }]}
                />
              </div>
            </div>
          )}

          {/* TAB 2: USER & ROLES MANAGEMENT */}
          {activeTab === "/users" && (
            <div className="space-y-6">
              <div className="flex flex-col">
                <h2 className="text-lg font-bold text-white">User Accounts & Roles Control</h2>
                <p className="text-xs text-neutral/60 mt-1">Assign system capabilities and enforce platform security policies.</p>
              </div>

              <Table
                data={mockUsers}
                onRowClick={(row) => {
                  setEditingUser(row);
                  setSelectedRole(row.role);
                }}
                columns={[
                  { header: "Full Name", accessor: "fullName", className: "font-semibold" },
                  { header: "Email Address", accessor: "email" },
                  {
                    header: "System Role",
                    accessor: (row) => (
                      <span className="px-2 py-0.5 rounded-full text-xs font-bold bg-white/10 text-white">
                        {row.role}
                      </span>
                    ),
                  },
                  { header: "Verification Status", accessor: "status", className: "text-accent font-semibold" },
                ]}
              />

              {/* Roles editing Modal */}
              <Dialog
                isOpen={!!editingUser}
                onClose={() => setEditingUser(null)}
                title="Modify Security Role Policies"
              >
                {editingUser && (
                  <div className="space-y-4 py-2">
                    <div>
                      <span className="text-xs text-neutral/60 font-bold uppercase block">User Profile</span>
                      <span className="text-sm font-semibold text-white mt-1 block">{editingUser.fullName} ({editingUser.email})</span>
                    </div>

                    <Select
                      label="Assign Role Level"
                      value={selectedRole}
                      onChange={(e) => setSelectedRole(e.target.value)}
                      options={[
                        { label: "Citizen (Default)", value: "CITIZEN" },
                        { label: "Government Department Executive", value: "GOVERNMENT_DEPARTMENT" },
                        { label: "Non-Governmental Organization (NGO)", value: "NGO" },
                        { label: "Academic Researcher", value: "RESEARCHER" },
                        { label: "System Administrator", value: "ADMINISTRATOR" },
                        { label: "Moderator Reviewer", value: "MODERATOR" },
                        { label: "Open Data Developer", value: "DEVELOPER" },
                      ]}
                    />

                    <div className="flex justify-end space-x-2 pt-4 border-t border-white/10">
                      <Button variant="filled" className="text-xs" onClick={handleSaveRole}>
                        Save Role Configurations
                      </Button>
                    </div>
                  </div>
                )}
              </Dialog>
            </div>
          )}

          {/* TAB 3: SYSTEM AUDIT LOG */}
          {activeTab === "/audit" && (
            <div className="space-y-6">
              <div className="flex flex-col">
                <h2 className="text-lg font-bold text-white">Platform Audit Trail logs</h2>
                <p className="text-xs text-neutral/60 mt-1">Immutable security ledger capturing database operations and endpoint access.</p>
              </div>

              <Table
                data={mockAuditLogs}
                columns={[
                  { header: "Timestamp", accessor: "timestamp" },
                  { header: "Action Author", accessor: "email", className: "font-semibold" },
                  { header: "Operation Type", accessor: "action" },
                  { header: "Target Database Table", accessor: "target" },
                  { header: "Client IP Address", accessor: "ip" },
                ]}
              />
            </div>
          )}

          {/* TAB 4: MICROSERVICES MONITORING */}
          {activeTab === "/monitoring" && (
            <div className="space-y-6">
              <div className="flex flex-col">
                <h2 className="text-lg font-bold text-white">Microservices Health Diagnostics</h2>
                <p className="text-xs text-neutral/60 mt-1">Real-time status updates of active cluster endpoints.</p>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {[
                  { name: "API Gateway (/graphql)", port: 8000, status: "ONLINE", latency: "14ms" },
                  { name: "Auth Service (/login)", port: 8001, status: "ONLINE", latency: "28ms" },
                  { name: "GIS Engine (/search)", port: 8002, status: "ONLINE", latency: "18ms" },
                  { name: "Digital Twin Engine (ws://)", port: 8003, status: "ONLINE", latency: "8ms" },
                  { name: "Project tracker (/milestones)", port: 8080, status: "ONLINE", latency: "35ms" },
                  { name: "Analytics aggregator (Kafka)", port: 8081, status: "ONLINE", latency: "60ms" },
                ].map((serv, index) => (
                  <Card key={index} hoverable className="flex items-center justify-between border-l-4 border-accent">
                    <div>
                      <h4 className="text-sm font-bold text-white">{serv.name}</h4>
                      <span className="text-[10px] text-neutral/50 block mt-0.5">Active Port: {serv.port}</span>
                    </div>
                    <div className="text-right">
                      <span className="inline-flex items-center px-1.5 py-0.5 rounded bg-accent/20 text-accent text-[10px] font-bold">
                        {serv.status}
                      </span>
                      <span className="text-xs text-neutral-light block mt-1">{serv.latency}</span>
                    </div>
                  </Card>
                ))}
              </div>
            </div>
          )}

          {/* TAB 5: GLOBAL SETTINGS */}
          {activeTab === "/settings" && (
            <Card hoverable={false} className="max-w-xl">
              <h2 className="text-sm font-bold text-white border-b border-white/5 pb-2 mb-4">Global Administration Settings</h2>
              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <div>
                    <span className="text-xs text-neutral-light font-semibold uppercase tracking-wider block">Maintenance mode</span>
                    <span className="text-[10px] text-neutral/50">Restricts platform writes to citizen accounts</span>
                  </div>
                  <Switch checked={false} onChange={() => {}} />
                </div>
              </div>
            </Card>
          )}
        </main>
      </div>
    </div>
  );
}
