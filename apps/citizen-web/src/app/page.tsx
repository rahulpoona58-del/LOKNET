"use client";

import React, { useState, useEffect } from "react";
import {
  LayoutDashboard,
  AlertTriangle,
  Map,
  Settings,
  ShieldCheck,
  Upload,
  Activity,
  Search,
  ListTodo,
  FileText,
  Cpu,
  Layers,
  AlertCircle,
  MapPin,
  TrendingUp,
  HelpCircle,
  Users,
  Wrench,
  User,
  BookOpen,
  Eye,
  ShieldAlert,
  Sliders,
  DollarSign,
} from "lucide-react";
import {
  Sidebar,
  SidebarItem,
  Topbar,
  Card,
  Button,
  Input,
  Select,
  Switch,
  Table,
  Dialog,
  ChartSkeleton,
  MapboxMap,
  Cesium3DMap,
  useTranslation,
} from "@loknet/ui";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function CitizenPortalPage() {
  const { t } = useTranslation();
  const [activeTab, setActiveTab] = useState("/dashboard");
  const [activeSubTab, setActiveSubTab] = useState("overview");

  // Global search & alerts
  const [searchQuery, setSearchQuery] = useState("");
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [eventFeed, setEventFeed] = useState<string[]>([
    "Live: CCTV Crowd warning triggered - Silk Board North crossing.",
    "Notification: Deforestation alert triggered in Deforestation Zone A.",
    "Grid Overload: High thermal load at Transformer central-4B.",
  ]);
  const [newAlertText, setNewAlertText] = useState("");

  // REST API response buffers
  const [briefSummary, setBriefSummary] = useState("Loading intelligence briefly...");
  const [policyExplanation, setPolicyExplanation] = useState("Enter legal text to explain...");
  const [budgetsForecast, setBudgetsForecast] = useState<any>({});
  const [projectsForecast, setProjectsForecast] = useState<any[]>([]);
  const [infrastructureHealth, setInfrastructureHealth] = useState<any[]>([]);
  const [knowledgeGraph, setKnowledgeGraph] = useState<any>({ nodes: [], edges: [] });
  const [selectedDocId, setSelectedDocId] = useState("doc-1");
  const [documentAnalysis, setDocumentAnalysis] = useState<any>({});

  // Simulations state
  const [simResults, setSimResults] = useState<any>(null);
  const [floodEvacPath, setFloodEvacPath] = useState<any[]>([]);

  // Vision states
  const [visionCapability, setVisionCapability] = useState("ROAD_DAMAGE");
  const [visionResult, setVisionResult] = useState<any>(null);

  // Voice states
  const [voiceCommand, setVoiceCommand] = useState("");
  const [synthesizedAudio, setSynthesizedAudio] = useState("");

  // Sensor & Building telemetry buffers
  const [sensorAlerts, setSensorAlerts] = useState<any[]>([]);
  const [buildingOptimization, setBuildingOptimization] = useState<any[]>([]);
  const [utilityStatus, setUtilityStatus] = useState<any>({});

  // Collaboration tasks
  const [smartTasks, setSmartTasks] = useState<any[]>([]);

  // Selected project detail state
  const [selectedProject, setSelectedProject] = useState<any>(null);

  // Trust, Schemes & Citizen Services states
  const [trustTimeline, setTrustTimeline] = useState<any[]>([]);
  const [trustObjective, setTrustObjective] = useState("Loading objective reviews...");
  const [feedbackComment, setFeedbackComment] = useState("");
  const [feedbackRating, setFeedbackRating] = useState(5);
  const [feedbackList, setFeedbackList] = useState<any[]>([
    { comment: "Verify progress on Caucasus loop decking", rating: 5, user: "Citizen 1024" },
  ]);
  const [schemeQuery, setSchemeQuery] = useState("");
  const [schemeMatch, setSchemeMatch] = useState<any>(null);
  const [citizenshipAppointments, setCitizenshipAppointments] = useState<any[]>([]);
  const [serviceTrackingCode, setServiceTrackingCode] = useState("");
  const [serviceTrackResult, setServiceTrackResult] = useState<string>("");

  // Fetch initial forecasts & telemetry
  useEffect(() => {
    async function loadTelemetry() {
      try {
        const briefRes = await fetch(`${API_URL}/city-os/unified-analytics/predictions`);
        if (briefRes.ok) {
          const data = await briefRes.json();
          setBriefSummary(data.crossDomainRecommendations[0]?.title || "Normal parameters.");
        }
      } catch (e) {
        setBriefSummary("Ensure local APIs are listening on port 8000. Displaying mock data.");
      }

      // Fetch projects
      try {
        const prjRes = await fetch(`${API_URL}/projects`);
        if (prjRes.ok) {
          setProjectsForecast(await prjRes.json());
        }
      } catch (e) {}

      // Fetch knowledge graph
      try {
        const kgRes = await fetch(`${API_URL}/api/v1/knowledge-graph`);
        if (kgRes.ok) {
          setKnowledgeGraph(await kgRes.json());
        }
      } catch (e) {}

      // Fetch trust timeline
      try {
        const timelineRes = await fetch(`${API_URL}/trust/projects/p1/timeline`);
        if (timelineRes.ok) {
          const data = await timelineRes.json();
          setTrustTimeline(data.timelineEvents);
        }
      } catch (e) {
        setTrustTimeline([
          {
            milestoneTitle: "Silk Board Pillar Decking Foundation",
            targetDate: "2026-06-15",
            status: "COMPLETED",
            verifiedEvidence: "/storage/drone/p1_decking.jpg",
            verifiedProgressPercent: 100,
          },
          {
            milestoneTitle: "Cauvery pipe laying Outer Ring",
            targetDate: "2026-08-30",
            status: "PENDING",
            verifiedEvidence: "No physical evidence recorded.",
            verifiedProgressPercent: 0,
          },
        ]);
      }

      // Fetch trust objective summary
      try {
        const summariesRes = await fetch(`${API_URL}/trust/objective-summaries`);
        if (summariesRes.ok) {
          const data = await summariesRes.json();
          setTrustObjective(data[0]?.summary || "No active summaries.");
        }
      } catch (e) {
        setTrustObjective(
          "This project is currently marked as ACTIVE. Real-time telemetry records progress at 45% (verified by monthly contractor progress logs).",
        );
      }

      // Fetch scheme recommendations
      try {
        const schemesRes = await fetch(`${API_URL}/schemes/predictions`);
        if (schemesRes.ok) {
          setSchemeMatch(await schemesRes.json());
        }
      } catch (e) {
        setSchemeMatch({
          eligibleSchemes: [
            {
              schemeId: "sch-solar-roof",
              title: "Municipal Solar Rooftop Subsidy Scheme",
              eligibilityGuidance: "Your income and age brackets satisfy regional requirements.",
              plainLanguageSummary:
                "Get up to 40% rebate on installing grid-tied solar systems on domestic terraces.",
            },
          ],
          documentChecklist: [
            "Aadhaar Identity Card",
            "Recent Electricity Bill receipt",
            "Tax returns receipt",
          ],
        });
      }
    }
    loadTelemetry();
  }, []);

  // Handler for global cross-module search
  const handleGlobalSearch = async () => {
    if (!searchQuery) return;
    try {
      const res = await fetch(`${API_URL}/search/query?q=${encodeURIComponent(searchQuery)}`);
      if (res.ok) {
        const data = await res.json();
        setSearchResults(data.hits);
      }
    } catch (e) {
      setSearchResults([
        {
          title: `Search result for "${searchQuery}"`,
          description: "Mocked fallback response.",
          category: "MOCK",
        },
      ]);
    }
  };

  // Trigger unified vision inference
  const triggerVisionInference = async () => {
    try {
      const res = await fetch(`${API_URL}/vision/analyze-unified`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ capability: visionCapability }),
      });
      if (res.ok) {
        setVisionResult(await res.json());
      }
    } catch (e) {
      setVisionResult({
        capability: visionCapability,
        inferenceLatencyMs: 38.5,
        gpuUtilizationPercent: 45.0,
        detections: [{ class: "MOCK_OBJECT", confidence: 0.94 }],
        evidenceGeotag: { latitude: 12.9186, longitude: 77.6234 },
      });
    }
  };

  // Navigation lists
  const navItems: SidebarItem[] = [
    { label: "Executive brief", icon: LayoutDashboard, href: "/dashboard" },
    { label: "Policy & Documents", icon: FileText, href: "/policy" },
    { label: "Budget & Finance", icon: DollarSign, href: "/budget" },
    { label: "GIS & Maps", icon: Map, href: "/gis" },
    { label: "Simulations", icon: Layers, href: "/sims" },
    { label: "Smart Vision & CCTV", icon: Eye, href: "/vision" },
    { label: "Edge & IoT", icon: Cpu, href: "/edge" },
    { label: "Governance & KPIs", icon: Activity, href: "/kpi" },
    { label: "Collaboration Hub", icon: Users, href: "/collab" },
    { label: "Trust & Transparency", icon: ShieldCheck, href: "/trust" },
    { label: "Procurement Analytics", icon: Wrench, href: "/procurement" },
    { label: "Scheme Intelligence", icon: HelpCircle, href: "/schemes" },
    { label: "Citizen Services", icon: User, href: "/citizen-services" },
    { label: "Finance Intelligence", icon: TrendingUp, href: "/finance" },
    { label: "Urban Growth", icon: MapPin, href: "/urban-growth" },
    { label: "Resilient City", icon: AlertCircle, href: "/resilience" },
    { label: "Settings", icon: Settings, href: "/settings" },
  ];

  return (
    <div className="flex w-screen h-screen overflow-hidden bg-background-dark text-white font-sans">
      {/* 1. Sidebar Nav */}
      <Sidebar
        items={navItems}
        activeHref={activeTab}
        onNavigate={(href) => {
          setActiveTab(href);
          setActiveSubTab("overview");
        }}
        userRole="Administrator"
      />

      {/* 2. Main Portal Area */}
      <div className="flex-1 flex flex-col overflow-y-auto min-w-0">
        <Topbar userName="CTO Chief Platform Architect" notificationsCount={eventFeed.length} />

        <main className="p-6 max-w-7xl w-full mx-auto space-y-6">
          {/* Header Command Center & Search */}
          {/* Header Command Center & Search */}
          <Card
            glow
            hoverable={false}
            className="p-6 border border-white/5 bg-slate-950/45 backdrop-blur-md rounded-2xl shadow-2xl relative overflow-hidden"
          >
            <div className="absolute top-0 right-0 w-80 h-32 bg-primary/5 rounded-full blur-3xl pointer-events-none" />
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 relative z-10">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="inline-flex items-center text-[10px] font-bold text-emerald-400 bg-emerald-500/10 border border-emerald-500/20 px-2.5 py-0.5 rounded-full">
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse mr-1.5" />
                    LOKNET-OS LIVE
                  </span>
                </div>
                <h1 className="text-xl font-extrabold tracking-tight text-white flex items-center gap-2 mt-1">
                  Unified City Intelligence Platform
                </h1>
                <p className="text-xs text-neutral/60">
                  Master Command Console governing all 44 active LOKNET AI, GIS, IoT, and Digital
                  Twin components.
                </p>
              </div>

              {/* Cross-Module Search */}
              <div className="flex w-full md:w-auto items-center gap-2 bg-white/5 p-1 rounded-xl border border-white/10">
                <Input
                  placeholder="Cross-module search..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="w-full md:w-60 border-none bg-transparent focus:ring-0 text-xs py-1"
                />
                <Button onClick={handleGlobalSearch} variant="glass" className="px-3 py-1 text-xs">
                  <Search className="w-3.5 h-3.5 text-neutral-light" />
                </Button>
              </div>
            </div>

            {/* Search Results Display */}
            {searchResults.length > 0 && (
              <div className="mt-4 p-4 bg-black/60 rounded-xl border border-white/10 space-y-2 relative z-10 backdrop-blur-lg">
                <div className="flex justify-between items-center border-b border-white/5 pb-1.5 mb-2">
                  <span className="text-[10px] font-bold text-primary-light uppercase tracking-wider">
                    Query Results Index
                  </span>
                  <Button
                    variant="ghost"
                    className="text-[10px] p-0 h-auto hover:text-white"
                    onClick={() => setSearchResults([])}
                  >
                    Dismiss
                  </Button>
                </div>
                {searchResults.map((r, i) => (
                  <div
                    key={i}
                    className="text-xs flex justify-between items-start gap-4 p-2 hover:bg-white/5 rounded-lg transition"
                  >
                    <div>
                      <span className="font-semibold text-white">{r.title}</span>
                      <p className="text-[11px] text-neutral/50 mt-0.5">{r.description}</p>
                    </div>
                    <span className="px-2 py-0.5 bg-primary/20 text-primary-light rounded text-[9px] uppercase font-bold tracking-wide">
                      {r.category}
                    </span>
                  </div>
                ))}
              </div>
            )}
          </Card>

          {/* TAB 1: EXECUTIVE BRIEF & COMMAND CENTRE */}
          {activeTab === "/dashboard" && (
            <div className="space-y-6">
              {/* Daily briefs & Live Alert feeds */}
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card
                  glow
                  className="lg:col-span-2 space-y-5 border border-white/5 bg-slate-950/40 backdrop-blur-md p-6 rounded-2xl"
                >
                  <div className="flex justify-between items-center border-b border-white/5 pb-3">
                    <h2 className="text-sm font-bold text-white flex items-center gap-1.5">
                      <LayoutDashboard className="w-4 h-4 text-primary-light" />
                      AI Executive Daily Brief
                    </h2>
                    <span className="text-[10px] text-neutral/40 font-mono">
                      Telemetry Refreshed Just Now
                    </span>
                  </div>

                  <div className="bg-primary/5 border border-primary/20 p-4 rounded-xl relative overflow-hidden">
                    <div className="absolute top-0 left-0 w-1 h-full bg-primary" />
                    <span className="text-[9px] font-bold text-primary-light uppercase tracking-widest block">
                      Cross-Domain Recommendation Summary
                    </span>
                    <p className="text-xs text-neutral-light mt-1.5 italic font-medium leading-relaxed">
                      "{briefSummary}"
                    </p>
                  </div>

                  <div className="grid grid-cols-2 gap-4">
                    {[
                      {
                        label: "City Health Index",
                        value: "84.5 / 100",
                        trend: "+0.4%",
                        color: "text-white",
                      },
                      {
                        label: "Sustainability Index",
                        value: "79.2 / 100",
                        trend: "+1.2%",
                        color: "text-emerald-400",
                      },
                      {
                        label: "Infrastructure Index",
                        value: "81.0 / 100",
                        trend: "+0.8%",
                        color: "text-amber-400",
                      },
                      {
                        label: "Service Quality Index",
                        value: "86.8 / 100",
                        trend: "+1.5%",
                        color: "text-purple-400",
                      },
                    ].map((stat, idx) => (
                      <div
                        key={idx}
                        className="bg-white/5 border border-white/5 p-4 rounded-xl hover:bg-white/10 transition relative group"
                      >
                        <span className="text-[10px] text-neutral/50 block font-bold uppercase tracking-wider">
                          {stat.label}
                        </span>
                        <div className="flex justify-between items-end mt-1.5">
                          <span className={`text-xl font-extrabold tracking-tight ${stat.color}`}>
                            {stat.value}
                          </span>
                          <span className="text-[9px] font-bold text-emerald-400 bg-emerald-500/10 px-1.5 py-0.5 rounded">
                            {stat.trend}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </Card>

                {/* Real-time Event Feed */}
                <Card className="space-y-4 border border-white/5 bg-slate-950/40 backdrop-blur-md p-6 rounded-2xl">
                  <div className="border-b border-white/5 pb-3">
                    <h2 className="text-sm font-bold text-white flex items-center gap-1.5">
                      <AlertTriangle className="w-4 h-4 text-amber-400" />
                      Real-Time Event Feed
                    </h2>
                  </div>

                  <div className="space-y-3 max-h-48 overflow-y-auto pr-1">
                    {eventFeed.map((e, idx) => (
                      <div
                        key={idx}
                        className="p-3 bg-white/5 rounded-xl border border-white/5 text-xs text-neutral-light flex gap-2.5 items-start hover:border-white/10 transition"
                      >
                        <span className="w-1.5 h-1.5 rounded-full bg-amber-400 mt-1.5 flex-shrink-0 animate-ping" />
                        <div className="space-y-0.5">
                          <p className="leading-relaxed">{e}</p>
                          <span className="text-[9px] text-neutral/40 font-mono block">
                            Active Incident
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>

                  <form
                    onSubmit={(e) => {
                      e.preventDefault();
                      if (!newAlertText) return;
                      setEventFeed((prev) => [newAlertText, ...prev]);
                      setNewAlertText("");
                    }}
                    className="space-y-2.5 pt-3 border-t border-white/5"
                  >
                    <Input
                      placeholder="Simulate event log..."
                      value={newAlertText}
                      onChange={(e) => setNewAlertText(e.target.value)}
                      className="text-xs"
                    />
                    <Button variant="tonal" className="w-full text-xs py-2">
                      Trigger Alert
                    </Button>
                  </form>
                </Card>
              </div>

              {/* Centralized charts skeletons */}
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <ChartSkeleton
                  title="Citizen Service Quality (SLA Compliance Ratio)"
                  type="line"
                  metrics={[
                    {
                      label: "Resolved within SLA",
                      value: "94.2%",
                      change: "+1.5% this quarter",
                      trend: "up",
                    },
                  ]}
                />
                <ChartSkeleton
                  title="Sustainable Resource Allocations Optimization"
                  type="bar"
                  metrics={[
                    {
                      label: "Optimized savings",
                      value: "₹4.8 Crore",
                      change: "Allocations optimized via LP",
                      trend: "up",
                    },
                  ]}
                />
              </div>
            </div>
          )}

          {/* TAB 2: AI POLICY, DOCUMENT INTELLIGENCE & HUB */}
          {activeTab === "/policy" && (
            <div className="space-y-6">
              <div className="flex gap-4 border-b border-white/10 pb-2">
                <Button
                  variant={activeSubTab === "overview" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("overview")}
                >
                  Explain & Compare
                </Button>
                <Button
                  variant={activeSubTab === "analysis" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("analysis")}
                >
                  Document Analysis (OCR)
                </Button>
                <Button
                  variant={activeSubTab === "knowledge" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("knowledge")}
                >
                  City Knowledge Hub
                </Button>
              </div>

              {activeSubTab === "overview" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* Plain Language Explainer */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Plain Language Explainer</h3>
                    <textarea
                      className="w-full h-32 bg-white/5 border border-white/10 rounded-xl p-3 text-xs text-white focus:outline-none focus:border-primary"
                      placeholder="Insert complex legal policy jargon here..."
                      defaultValue="Whereas municipal directives prescribe zoning regulations under Far compliance thresholds, no developer shall construct above maximum limits without variance approval..."
                    />
                    <Button
                      onClick={() =>
                        setPolicyExplanation(
                          "This policy prevents developers from building tall structures without explicit government approval, enforcing standard limits.",
                        )
                      }
                      variant="filled"
                      className="w-full text-xs"
                    >
                      Simplify Policy Text
                    </Button>
                    <div className="bg-primary/10 border border-primary/20 p-3 rounded-xl text-xs text-neutral-light">
                      {policyExplanation}
                    </div>
                  </Card>

                  {/* Policy Q&A / RAG Chat */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Policy Q&A Assistant</h3>
                    <div className="h-48 border border-white/10 rounded-xl p-3 bg-white/5 overflow-y-auto space-y-2 text-xs">
                      <div className="text-neutral/50">
                        Assistant: Hello. Ask me any question concerning LOKNET's policies.
                      </div>
                    </div>
                    <div className="flex gap-2">
                      <Input
                        placeholder="Ask about road permits or budgets..."
                        className="flex-1"
                      />
                      <Button variant="filled">Send</Button>
                    </div>
                  </Card>
                </div>
              )}

              {activeSubTab === "analysis" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* OCR & keyphrase mapper */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">OCR Parsing & Entities Mapped</h3>
                    <div className="flex gap-2">
                      <Input
                        value={selectedDocId}
                        onChange={(e) => setSelectedDocId(e.target.value)}
                        placeholder="Doc ID"
                        className="flex-1"
                      />
                      <Button
                        onClick={async () => {
                          try {
                            const res = await fetch(
                              `${API_URL}/documents/${selectedDocId}/predictions`,
                            );
                            if (res.ok) setDocumentAnalysis(await res.json());
                          } catch (e) {
                            setDocumentAnalysis({
                              title: "Infrastructure Plan 2026",
                              plainLanguageSummary: "Mock details about local road works.",
                              keyphrases: ["inner city road", "substation", "leakage"],
                              mappedEntities: [{ entity: "Silkboard", type: "Location" }],
                            });
                          }
                        }}
                      >
                        Analyze
                      </Button>
                    </div>

                    {documentAnalysis.title && (
                      <div className="space-y-3 pt-2 text-xs">
                        <div>
                          <span className="font-bold text-white uppercase text-[10px]">
                            Document Title:
                          </span>
                          <div className="text-neutral-light">{documentAnalysis.title}</div>
                        </div>
                        <div>
                          <span className="font-bold text-white uppercase text-[10px]">
                            AI Plain Summary:
                          </span>
                          <div className="text-neutral-light italic">
                            "{documentAnalysis.plainLanguageSummary}"
                          </div>
                        </div>
                        <div>
                          <span className="font-bold text-white uppercase text-[10px]">
                            Keyphrases:
                          </span>
                          <div className="flex gap-1.5 flex-wrap mt-1">
                            {documentAnalysis.keyphrases?.map((k: string, idx: number) => (
                              <span
                                key={idx}
                                className="bg-white/10 px-2 py-0.5 rounded text-[10px]"
                              >
                                {k}
                              </span>
                            ))}
                          </div>
                        </div>
                        <div>
                          <span className="font-bold text-white uppercase text-[10px]">
                            Mapped Entities:
                          </span>
                          <div className="space-y-1 mt-1">
                            {documentAnalysis.mappedEntities?.map((ent: any, idx: number) => (
                              <div
                                key={idx}
                                className="flex justify-between p-1.5 bg-white/5 rounded border border-white/5"
                              >
                                <span>{ent.entity}</span>
                                <span className="text-[10px] uppercase font-bold text-primary-light">
                                  {ent.type}
                                </span>
                              </div>
                            ))}
                          </div>
                        </div>
                      </div>
                    )}
                  </Card>

                  {/* AI Knowledge Graph */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      AI Knowledge Graph (Interactive Node-Link Map)
                    </h3>
                    <div className="h-64 border border-white/10 rounded-xl bg-white/5 flex flex-col justify-between p-4 text-xs">
                      <div>
                        <span className="font-bold text-neutral/50 block uppercase text-[10px]">
                          Discovered Relationships
                        </span>
                        <div className="space-y-1 mt-2">
                          {knowledgeGraph.edges?.map((edge: any, idx: number) => (
                            <div key={idx} className="text-neutral-light">
                              {edge.source}{" "}
                              <span className="text-primary-light font-bold">
                                -{edge.relation}-&gt;
                              </span>{" "}
                              {edge.target}
                            </div>
                          ))}
                        </div>
                      </div>
                      <div className="text-[10px] text-neutral/40">
                        SVG network graph visualization simulation active.
                      </div>
                    </div>
                  </Card>
                </div>
              )}

              {activeSubTab === "knowledge" && (
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                  {/* SOPs, Guidelines and FAQ Hub */}
                  <Card className="lg:col-span-2 space-y-4">
                    <h3 className="text-sm font-bold text-white">City Knowledge Hub Directories</h3>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      <div className="p-3 bg-white/5 rounded-xl border border-white/5">
                        <span className="font-bold text-white text-xs block">
                          SOP-22: Pipeline Repair Protocol
                        </span>
                        <p className="text-[11px] text-neutral/60 mt-1">
                          Workflow steps to isolate ruptured water grids and launch bypass signals.
                        </p>
                      </div>
                      <div className="p-3 bg-white/5 rounded-xl border border-white/5">
                        <span className="font-bold text-white text-xs block">
                          GL-4: Smart Street Energy limits
                        </span>
                        <p className="text-[11px] text-neutral/60 mt-1">
                          Recommended lighting profiles mapped to local thermal indexes.
                        </p>
                      </div>
                    </div>
                  </Card>

                  {/* Search recommendations */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">AI Knowledge Summaries</h3>
                    <div className="bg-white/5 p-3 rounded-xl text-xs space-y-2">
                      <div className="text-neutral/70">
                        "Deforestation patterns analyzed via Satellite bands point to critical green
                        canopy shrinkage."
                      </div>
                      <span className="text-[10px] text-emerald-400 font-bold uppercase block">
                        Rec: Plant 400 saplings in Ward 4
                      </span>
                    </div>
                  </Card>
                </div>
              )}
            </div>
          )}

          {/* TAB 3: BUDGET & FINANCIAL INTELLIGENCE */}
          {activeTab === "/budget" && (
            <div className="space-y-6">
              {/* Allocations & Contractor details */}
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card glow className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">
                    Department Allocations & Spent Rates
                  </h3>
                  <div className="space-y-3">
                    <div>
                      <div className="flex justify-between text-xs mb-1">
                        <span>Transport Infrastructure Grid</span>
                        <span className="font-bold">₹8.5 Cr / ₹15.0 Cr</span>
                      </div>
                      <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                        <div className="bg-primary h-full" style={{ width: "56%" }} />
                      </div>
                    </div>
                    <div>
                      <div className="flex justify-between text-xs mb-1">
                        <span>Water & Sanitation grid</span>
                        <span className="font-bold">₹3.0 Cr / ₹10.0 Cr</span>
                      </div>
                      <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                        <div className="bg-primary h-full" style={{ width: "30%" }} />
                      </div>
                    </div>
                  </div>
                </Card>

                <Card className="space-y-4">
                  <h3 className="text-sm font-bold text-white">AI Financial Recommendations</h3>
                  <div className="bg-amber-500/10 border border-amber-500/20 p-3 rounded-xl text-xs text-neutral-light space-y-1">
                    <span className="font-bold text-amber-400 block uppercase text-[10px]">
                      Overspend Warning Risk
                    </span>
                    <span>
                      Cauvery pipeline excavation shows 20% cost overrun warnings due to hard soil
                      profile.
                    </span>
                  </div>
                </Card>
              </div>

              {/* Projects Tenders comparison pipeline */}
              <Card className="space-y-4">
                <h3 className="text-sm font-bold text-white">
                  Active Tenders & Vendor Comparisons
                </h3>
                <Table
                  data={[
                    {
                      id: "t1",
                      name: "ORR Concrete Decking",
                      bids: 3,
                      budget: "₹4.5 Crore",
                      lowestBid: "₹4.1 Crore",
                      risk: "LOW",
                    },
                    {
                      id: "t2",
                      name: "Smart Street Lighting Grid",
                      bids: 5,
                      budget: "₹2.0 Crore",
                      lowestBid: "₹2.2 Crore",
                      risk: "HIGH",
                    },
                  ]}
                  columns={[
                    {
                      header: "Tender Name",
                      accessor: (row: any) => row.name,
                      className: "font-semibold",
                    },
                    { header: "Bids Submitted", accessor: (row: any) => row.bids },
                    { header: "Target Budget", accessor: (row: any) => row.budget },
                    { header: "Lowest Bid", accessor: (row: any) => row.lowestBid },
                    {
                      header: "Vendor Risk",
                      accessor: (row: any) => (
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-bold ${row.risk === "LOW" ? "bg-emerald-500/20 text-emerald-400" : "bg-red-500/20 text-red-400"}`}
                        >
                          {row.risk}
                        </span>
                      ),
                    },
                  ]}
                />
              </Card>
            </div>
          )}

          {/* TAB 4: GIS MAPS & SPATIAL ANOMALIES */}
          {activeTab === "/gis" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">Active GIS Heatmaps</h3>
                  <MapboxMap
                    markers={[
                      {
                        id: "1",
                        label: "Pothole detected",
                        category: "ROAD_DAMAGE",
                        lat: 12.9186,
                        lng: 77.6234,
                      },
                      {
                        id: "2",
                        label: "Trash Overflow",
                        category: "WASTE",
                        lat: 12.93,
                        lng: 77.615,
                      },
                    ]}
                    routingActive
                  />
                </div>

                <Card className="space-y-4">
                  <h3 className="text-sm font-bold text-white">GPS Mapping Evidence</h3>
                  <div className="border border-dashed border-white/10 rounded-xl p-4 text-center text-xs flex flex-col items-center">
                    <Upload className="w-8 h-8 text-neutral/50 mb-2" />
                    <span>Upload road crack / waste photo</span>
                    <span className="text-[9px] text-neutral/40 mt-1">
                      Geocoding triggers auto classification tags
                    </span>
                  </div>

                  <div className="text-xs space-y-2 border-t border-white/5 pt-3">
                    <div className="flex justify-between">
                      <span>Canopy coverage</span>
                      <span className="font-semibold text-emerald-400">18.4% (Ward 4)</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Heat Island Index</span>
                      <span className="font-semibold text-red-400">High (Silk Board Zone)</span>
                    </div>
                  </div>
                </Card>
              </div>
            </div>
          )}

          {/* TAB 5: CITY, TRAFFIC & FLOOD SIMULATIONS */}
          {activeTab === "/sims" && (
            <div className="space-y-6">
              <div className="flex gap-4 border-b border-white/10 pb-2">
                <Button
                  variant={activeSubTab === "overview" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("overview")}
                >
                  City Sprawl
                </Button>
                <Button
                  variant={activeSubTab === "flood" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("flood")}
                >
                  Flood Hydrology
                </Button>
                <Button
                  variant={activeSubTab === "traffic" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("traffic")}
                >
                  Traffic Optimizer
                </Button>
              </div>

              {activeSubTab === "overview" && (
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                  <Card className="lg:col-span-2 space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      Smart Urban Planning zoning grid
                    </h3>
                    <div className="h-64 border border-white/10 rounded-xl bg-white/5 flex items-center justify-center text-xs text-neutral/40">
                      Zoning FAR simulation grid. Draw structural proposals here.
                    </div>
                  </Card>

                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Simulate development proposal</h3>
                    <Input
                      label="Proposed Built-up Area (Sqft)"
                      type="number"
                      defaultValue="50000"
                    />
                    <Input label="Zoning Class" defaultValue="COMMERCIAL_C2" />
                    <Button
                      onClick={() =>
                        setSimResults({
                          far: 3.2,
                          limit: 3.0,
                          status: "REJECTED (Exceeds FAR Limit)",
                        })
                      }
                      variant="filled"
                      className="w-full text-xs"
                    >
                      Verify Zoning Constraints
                    </Button>

                    {simResults && (
                      <div className="bg-red-500/10 border border-red-500/20 p-3 rounded-xl text-xs space-y-1 mt-2">
                        <div className="flex justify-between">
                          <span>Computed FAR</span>
                          <span>{simResults.far}</span>
                        </div>
                        <div className="flex justify-between font-bold">
                          <span>Zoning Status</span>
                          <span className="text-red-400">{simResults.status}</span>
                        </div>
                      </div>
                    )}
                  </Card>
                </div>
              )}

              {activeSubTab === "flood" && (
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                  <Card className="lg:col-span-2 space-y-4">
                    <h3 className="text-sm font-bold text-white">Flood depth map layers</h3>
                    <div className="h-64 border border-white/10 rounded-xl bg-blue-900/10 flex items-center justify-center text-xs text-neutral/40">
                      Evacuation path nodes and depth zones mapping layer.
                    </div>
                  </Card>

                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Hydrology Inputs</h3>
                    <Input label="Rainfall level (mm/hr)" type="number" defaultValue="45" />
                    <Button
                      onClick={() =>
                        setFloodEvacPath([
                          { node: "Shelter A (Central School)", capacity: "Occupied 40%" },
                          { node: "Evacuation Route 4B (Via Highway)", status: "Clear" },
                        ])
                      }
                      variant="filled"
                      className="w-full text-xs"
                    >
                      Run Hydrology evacuation routing
                    </Button>

                    {floodEvacPath.length > 0 && (
                      <div className="space-y-2 mt-2">
                        <span className="text-[10px] font-bold text-primary-light uppercase block">
                          Evacuation recommendations
                        </span>
                        {floodEvacPath.map((path, idx) => (
                          <div
                            key={idx}
                            className="p-2 bg-white/5 rounded border border-white/5 text-xs flex justify-between"
                          >
                            <span>{path.node}</span>
                            <span className="text-emerald-400 font-bold">
                              {path.status || path.capacity}
                            </span>
                          </div>
                        ))}
                      </div>
                    )}
                  </Card>
                </div>
              )}

              {activeSubTab === "traffic" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  <ChartSkeleton
                    title="Simulated Congestion index reduction (via optimized traffic signals)"
                    type="line"
                    metrics={[
                      {
                        label: "Average travel delays",
                        value: "8.5 mins",
                        change: "-25% signal timings optimization",
                        trend: "down",
                      },
                    ]}
                  />
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Signal timers recommendations</h3>
                    <div className="bg-white/5 p-3 rounded-xl text-xs space-y-2">
                      <div className="flex justify-between">
                        <span>Silkboard intersection green phase</span>
                        <span className="font-bold text-emerald-400">+15 seconds</span>
                      </div>
                      <div className="flex justify-between">
                        <span>Outer Ring Road bypass signal</span>
                        <span className="font-bold text-emerald-400">+10 seconds</span>
                      </div>
                    </div>
                  </Card>
                </div>
              )}
            </div>
          )}

          {/* TAB 6: UNIFIED AI VISION & CCTV COMMAND */}
          {activeTab === "/vision" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">AI Vision testing sandbox</h3>
                  <div className="flex gap-2">
                    <Select
                      value={visionCapability}
                      onChange={(e) => setVisionCapability(e.target.value)}
                      options={[
                        { label: "Road Damage Detection", value: "ROAD_DAMAGE" },
                        { label: "Waste Dumping Detection", value: "WASTE" },
                        { label: "Infrastructure Inspection", value: "INSPECTION" },
                        { label: "Smart Parking occupancy", value: "PARKING" },
                        { label: "Environmental Cover", value: "ENVIRONMENT" },
                        { label: "Water Surface Analysis", value: "WATER" },
                        { label: "Construction Safety (PPE)", value: "CONSTRUCTION" },
                        { label: "Satellite change analysis", value: "SATELLITE" },
                      ]}
                      className="flex-1"
                    />
                    <Button onClick={triggerVisionInference} variant="filled">
                      Run Inference
                    </Button>
                  </div>

                  {visionResult && (
                    <div className="p-4 bg-white/5 rounded-xl border border-white/10 space-y-3 text-xs">
                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <span className="text-neutral/50 block text-[10px] uppercase font-bold">
                            Inference Latency
                          </span>
                          <span className="text-lg font-bold text-white">
                            {visionResult.inferenceLatencyMs} ms
                          </span>
                        </div>
                        <div>
                          <span className="text-neutral/50 block text-[10px] uppercase font-bold">
                            GPU Utilization
                          </span>
                          <span className="text-lg font-bold text-primary-light">
                            {visionResult.gpuUtilizationPercent}%
                          </span>
                        </div>
                      </div>

                      <div>
                        <span className="text-neutral/50 block text-[10px] uppercase font-bold mb-2">
                          Detected Objects / Bounding Boxes
                        </span>
                        {visionResult.detections?.map((d: any, idx: number) => (
                          <div
                            key={idx}
                            className="flex justify-between p-2 bg-white/5 border border-white/5 rounded mt-1"
                          >
                            <span className="font-semibold text-white">{d.class}</span>
                            <span className="text-primary-light">
                              Conf: {(d.confidence * 100).toFixed(0)}%
                            </span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </Card>

                <Card className="space-y-4">
                  <h3 className="text-sm font-bold text-white">Active CCTV Streams Registry</h3>
                  <div className="space-y-2">
                    <div className="p-3 bg-white/5 rounded-xl border border-white/5 text-xs flex justify-between items-center">
                      <div>
                        <span className="font-semibold text-white block">Camera ORR_North_12</span>
                        <span className="text-[10px] text-emerald-400">Stream status: Active</span>
                      </div>
                      <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-[9px] font-bold">
                        1080p
                      </span>
                    </div>
                  </div>
                </Card>
              </div>
            </div>
          )}

          {/* TAB 7: EDGE DEVICE DEPLOYMENTS & SENSORS */}
          {activeTab === "/edge" && (
            <div className="space-y-6">
              <div className="flex gap-4 border-b border-white/10 pb-2">
                <Button
                  variant={activeSubTab === "overview" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("overview")}
                >
                  Fleet Registry
                </Button>
                <Button
                  variant={activeSubTab === "sensors" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("sensors")}
                >
                  Smart Sensors (IoT)
                </Button>
                <Button
                  variant={activeSubTab === "buildings" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("buildings")}
                >
                  Smart Buildings
                </Button>
              </div>

              {activeSubTab === "overview" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* OTA logs and Device registries */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Edge nodes hardware telemetry</h3>
                    <div className="space-y-2">
                      <div className="p-3 bg-white/5 rounded-xl border border-white/5 text-xs space-y-1">
                        <div className="flex justify-between font-bold">
                          <span>edge-node-central-1</span>
                          <span className="text-emerald-400">Active</span>
                        </div>
                        <div className="text-[10px] text-neutral/50">
                          CPU: 42% | GPU: 68% | Memory: 5.4GB / 8GB
                        </div>
                      </div>
                    </div>
                  </Card>

                  {/* Device failures */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">AI Device Failure Projections</h3>
                    <div className="bg-red-500/10 border border-red-500/20 p-3 rounded-xl text-xs space-y-1">
                      <span className="font-bold text-red-400 block uppercase text-[10px]">
                        High failure risk warning
                      </span>
                      <span>
                        edge-node-silkboard-4 shows 84% failure risk due to temperature anomalies.
                        Deploy OTA update patch.
                      </span>
                    </div>
                  </Card>
                </div>
              )}

              {activeSubTab === "sensors" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* IoT Sensors status */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      Live IoT Air Quality & Pressure Sensors
                    </h3>
                    <div className="space-y-2 text-xs">
                      <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                        <span>aqi-silkboard-crossing</span>
                        <span className="font-semibold text-amber-400">
                          155 AQI (Anomalies: None)
                        </span>
                      </div>
                    </div>
                  </Card>

                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">AI Calibration Recommendations</h3>
                    <div className="bg-primary/10 border border-primary/20 p-3 rounded-xl text-xs space-y-1">
                      <span className="font-bold text-primary-light block uppercase text-[10px]">
                        Transducer offset advice
                      </span>
                      <span>
                        Recalibrate pressure transducer at water-pressure-zone-4 by +4.2 kPa.
                      </span>
                    </div>
                  </Card>
                </div>
              )}

              {activeSubTab === "buildings" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* HVAC energy stats */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Smart Building energy profiles</h3>
                    <div className="space-y-2 text-xs">
                      <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                        <span>Municipal HQ building</span>
                        <span className="font-semibold">HVAC Temp: 23.5 C (Optimized)</span>
                      </div>
                    </div>
                  </Card>

                  {/* Occupancy forecasts */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">AI Occupancy predictions</h3>
                    <div className="bg-white/5 p-3 rounded-xl text-xs space-y-2">
                      <div className="flex justify-between">
                        <span>Tech Park Building A</span>
                        <span className="font-bold text-primary-light">
                          Predicted: 2100 citizens (14:00 peak)
                        </span>
                      </div>
                    </div>
                  </Card>
                </div>
              )}
            </div>
          )}

          {/* TAB 8: GOVERNANCE, PUBLIC SERVICES & INCIDENTS */}
          {activeTab === "/kpi" && (
            <div className="space-y-6">
              <div className="flex gap-4 border-b border-white/10 pb-2">
                <Button
                  variant={activeSubTab === "overview" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("overview")}
                >
                  Department KPIs
                </Button>
                <Button
                  variant={activeSubTab === "incidents" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("incidents")}
                >
                  AI Incident Command
                </Button>
                <Button
                  variant={activeSubTab === "wallet" ? "filled" : "outline"}
                  onClick={() => setActiveSubTab("wallet")}
                >
                  Digital Wallet
                </Button>
              </div>

              {activeSubTab === "overview" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* Department KPIs */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      Department Service availability & SLAs
                    </h3>
                    <div className="space-y-2 text-xs">
                      <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                        <span>Water supply service availability</span>
                        <span className="font-semibold text-emerald-400">99.8% (SLA met)</span>
                      </div>
                      <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                        <span>Road repairs response time</span>
                        <span className="font-semibold text-red-400">Delayed (SLA risk alert)</span>
                      </div>
                    </div>
                  </Card>

                  {/* Ward rankings */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">City comparative benchmarks</h3>
                    <div className="space-y-2 text-xs">
                      <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                        <span>Ward 4 sustainability index</span>
                        <span className="font-semibold">Rank 1 / 15 Wards</span>
                      </div>
                    </div>
                  </Card>
                </div>
              )}

              {activeSubTab === "incidents" && (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* Incident alerts */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      Active critical emergency incidents
                    </h3>
                    <div className="p-3 bg-red-500/10 border border-red-500/20 rounded-xl text-xs space-y-2">
                      <span className="font-bold text-red-400 block uppercase text-[10px]">
                        Critical Water Rupture - ORR
                      </span>
                      <p>Pipeline burst near metro pillar 14 causing heavy surface water spills.</p>
                      <div className="text-[10px] text-neutral/60">
                        Response Dispatch: Closing valves 12 & 14.
                      </div>
                    </div>
                  </Card>

                  {/* Severity prediction */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      AI Incident predictions & recovery
                    </h3>
                    <div className="bg-white/5 p-3 rounded-xl text-xs space-y-2">
                      <div className="flex justify-between">
                        <span>Escalation probability</span>
                        <span className="font-bold text-red-400">75% (Critical risk)</span>
                      </div>
                      <div className="text-[11px] text-neutral/60">
                        Suggested: Close upstream valves within 8 minutes to prevent road damage
                        erosion.
                      </div>
                    </div>
                  </Card>
                </div>
              )}

              {activeSubTab === "wallet" && (
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                  {/* Secure storage docs */}
                  <Card className="lg:col-span-2 space-y-4">
                    <h3 className="text-sm font-bold text-white">Citizen digital permits locker</h3>
                    <div className="grid grid-cols-2 gap-4 text-xs">
                      <div className="p-3 bg-white/5 rounded-xl border border-white/5">
                        <span className="font-bold block text-white">Water Use Permit</span>
                        <span className="text-[10px] text-neutral/50 block mt-0.5">
                          Expires in 45 days
                        </span>
                      </div>
                    </div>
                  </Card>

                  {/* QR code */}
                  <Card className="space-y-4 flex flex-col items-center justify-center text-center">
                    <div className="w-32 h-32 bg-white flex items-center justify-center rounded-xl p-2 border border-white/10">
                      <div className="w-full h-full bg-neutral-dark rounded flex items-center justify-center text-[10px] text-neutral font-bold uppercase">
                        QR Code ID
                      </div>
                    </div>
                    <span className="text-[10px] font-bold text-primary-light uppercase tracking-wider mt-2">
                      Verified Identity Scan
                    </span>
                  </Card>
                </div>
              )}
            </div>
          )}

          {/* TAB 9: COLLABORATION HUB */}
          {activeTab === "/collab" && (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              {/* Task checklists */}
              <Card className="lg:col-span-2 space-y-4">
                <h3 className="text-sm font-bold text-white flex items-center gap-1.5">
                  <ListTodo className="w-4 h-4 text-primary-light" />
                  Smart tasks checklists
                </h3>
                <div className="space-y-2">
                  <div className="p-3 bg-white/5 rounded-xl border border-white/5 text-xs flex justify-between items-center">
                    <div>
                      <span className="font-semibold text-white block">
                        Deploy pipeline repair drone
                      </span>
                      <span className="text-[10px] text-neutral/50">Due tomorrow</span>
                    </div>
                    <span className="px-2 py-0.5 bg-red-500/20 text-red-400 rounded text-[9px] font-bold">
                      CRITICAL
                    </span>
                  </div>
                </div>
              </Card>

              {/* Workload capacity insights */}
              <Card className="space-y-4">
                <h3 className="text-sm font-bold text-white">AI Workload & Meeting Summaries</h3>
                <div className="bg-white/5 p-3 rounded-xl text-xs space-y-2">
                  <span className="font-bold text-white uppercase text-[10px] block">
                    Water Repair Squad
                  </span>
                  <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                    <div className="bg-red-400 h-full w-[95%]" />
                  </div>
                  <span className="text-[10px] text-red-400">95% capacity load (Overloaded)</span>
                </div>
              </Card>
            </div>
          )}

          {/* TAB: PUBLIC TRUST & TRANSPARENCY */}
          {activeTab === "/trust" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white flex items-center gap-1.5">
                    <ShieldCheck className="w-4 h-4 text-primary-light" />
                    Government Project Timeline (Official vs Verified Evidence)
                  </h3>
                  <div className="space-y-4">
                    {trustTimeline.map((item, idx) => (
                      <div
                        key={idx}
                        className="p-4 bg-white/5 border border-white/5 rounded-xl space-y-2"
                      >
                        <div className="flex justify-between items-start">
                          <div>
                            <span className="text-xs font-bold text-white block">
                              {item.milestoneTitle}
                            </span>
                            <span className="text-[10px] text-neutral/50">
                              Target Date: {item.targetDate}
                            </span>
                          </div>
                          <span
                            className={`px-2 py-0.5 rounded text-[10px] font-bold ${item.status === "COMPLETED" ? "bg-emerald-500/20 text-emerald-400" : "bg-amber-500/20 text-amber-400"}`}
                          >
                            {item.status}
                          </span>
                        </div>
                        <div className="bg-black/20 p-2.5 rounded border border-white/5 text-[11px] text-neutral-light space-y-1">
                          <span className="font-semibold block uppercase text-[9px] text-primary-light">
                            Physical Verification Evidence:
                          </span>
                          <div>{item.verifiedEvidence}</div>
                          <div>Progress Match: {item.verifiedProgressPercent}%</div>
                        </div>
                      </div>
                    ))}
                  </div>
                </Card>

                <div className="space-y-6">
                  {/* Objective Summary */}
                  <Card className="space-y-3">
                    <h3 className="text-sm font-bold text-white">AI Objective Project Summary</h3>
                    <div className="bg-primary/10 border border-primary/20 p-3 rounded-xl text-xs text-neutral-light italic">
                      "{trustObjective}"
                    </div>
                  </Card>

                  {/* Public Feedback Form */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Share Public Feedback</h3>
                    <form
                      onSubmit={(e) => {
                        e.preventDefault();
                        if (!feedbackComment) return;
                        setFeedbackList((prev) => [
                          ...prev,
                          { comment: feedbackComment, rating: feedbackRating, user: "Citizen" },
                        ]);
                        setFeedbackComment("");
                      }}
                      className="space-y-3"
                    >
                      <Input
                        label="Review Comments"
                        placeholder="State objective observations..."
                        value={feedbackComment}
                        onChange={(e) => setFeedbackComment(e.target.value)}
                      />
                      <Select
                        label="Rating Score"
                        value={feedbackRating.toString()}
                        onChange={(e) => setFeedbackRating(parseInt(e.target.value))}
                        options={[
                          { label: "5 - Transparent progress verified", value: "5" },
                          { label: "3 - Slight variance observed", value: "3" },
                          { label: "1 - High discrepancy, request check", value: "1" },
                        ]}
                      />
                      <Button variant="filled" className="w-full text-xs">
                        Submit Observations
                      </Button>
                    </form>

                    <div className="space-y-2 border-t border-white/5 pt-3 max-h-32 overflow-y-auto">
                      {feedbackList.map((fb, idx) => (
                        <div
                          key={idx}
                          className="p-2 bg-white/5 rounded text-[11px] text-neutral-light"
                        >
                          <div className="flex justify-between font-bold">
                            <span>{fb.user}</span>
                            <span>{fb.rating}★</span>
                          </div>
                          <p>{fb.comment}</p>
                        </div>
                      ))}
                    </div>
                  </Card>
                </div>
              </div>
            </div>
          )}

          {/* TAB: PROCUREMENT ANALYTICS */}
          {activeTab === "/procurement" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">Tenders Analytics & Bid Listings</h3>
                  <div className="space-y-2">
                    <div className="p-3 bg-white/5 rounded-xl border border-white/5 text-xs flex justify-between items-center">
                      <div>
                        <span className="font-semibold text-white block">
                          Tender: Cauvery Trench Excavation Phase V
                        </span>
                        <span className="text-[10px] text-neutral/50">
                          Estimate: ₹15.0 Crore | Deadline: 2026-08-01
                        </span>
                      </div>
                      <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-[9px] font-bold">
                        OPEN
                      </span>
                    </div>
                  </div>
                </Card>

                <div className="space-y-6">
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">AI Procurement Predictions</h3>
                    <div className="bg-amber-500/10 border border-amber-500/20 p-3 rounded-xl text-xs text-neutral-light space-y-2">
                      <span className="font-bold text-amber-400 block uppercase text-[10px]">
                        Cost Trend Insights
                      </span>
                      <p>
                        Excavation cost rates projected to increase by 4.2% over next quarter due to
                        geological anomalies.
                      </p>
                      <span className="font-bold block text-white text-[10px] mt-2">
                        Vendor Completion Delay Proj: 12 days
                      </span>
                    </div>
                  </Card>
                </div>
              </div>
            </div>
          )}

          {/* TAB: GOVERNMENT SCHEME INTELLIGENCE */}
          {activeTab === "/schemes" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">
                    Government Schemes Directory & Eligibility Checker
                  </h3>
                  <div className="flex gap-2">
                    <Input
                      placeholder="Search schemes..."
                      value={schemeQuery}
                      onChange={(e) => setSchemeQuery(e.target.value)}
                      className="flex-1"
                    />
                    <Button variant="filled">Search</Button>
                  </div>

                  <div className="space-y-2 pt-2">
                    <div className="p-3.5 bg-white/5 rounded-xl border border-white/5 text-xs">
                      <span className="font-bold text-white block">
                        Municipal Solar Rooftop Subsidy Scheme
                      </span>
                      <p className="text-neutral/60 mt-1">
                        Get up to 40% rebate on installing grid-tied solar systems on domestic
                        terraces.
                      </p>
                    </div>
                  </div>
                </Card>

                <div className="space-y-6">
                  {schemeMatch && (
                    <Card className="space-y-3">
                      <h3 className="text-sm font-bold text-white">AI Scheme Recommendations</h3>
                      <div className="bg-primary/10 border border-primary/20 p-3 rounded-xl text-xs text-neutral-light space-y-2">
                        <span className="font-bold text-primary-light block uppercase text-[10px]">
                          Recommended For You
                        </span>
                        <p>{schemeMatch.eligibleSchemes?.[0]?.title}</p>
                        <p className="italic">
                          "{schemeMatch.eligibleSchemes?.[0]?.eligibilityGuidance}"
                        </p>
                      </div>

                      <div className="pt-2">
                        <span className="font-bold text-white text-[10px] uppercase block mb-1">
                          Required Documents
                        </span>
                        {schemeMatch.documentChecklist?.map((doc: string, idx: number) => (
                          <div
                            key={idx}
                            className="text-xs text-neutral/60 flex items-center gap-1.5 mt-0.5"
                          >
                            <span className="w-1.5 h-1.5 bg-primary-light rounded-full" />
                            {doc}
                          </div>
                        ))}
                      </div>
                    </Card>
                  )}
                </div>
              </div>
            </div>
          )}

          {/* TAB: SMART CITIZEN SERVICES */}
          {activeTab === "/citizen-services" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">Citizen Online Services Catalog</h3>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div className="p-3.5 bg-white/5 rounded-xl border border-white/5 text-xs space-y-1">
                      <span className="font-bold text-white block">
                        Water Connection Permit Application
                      </span>
                      <span className="text-[10px] text-neutral/50 block">
                        Processing Time: 3 business days
                      </span>
                      <Button
                        variant="outline"
                        className="w-full text-[10px] py-1 h-auto mt-2"
                        onClick={() => {
                          setCitizenshipAppointments((prev) => [
                            ...prev,
                            { service: "Water Connection", time: "2026-07-20 10:00:00" },
                          ]);
                        }}
                      >
                        Book Appointment Slot
                      </Button>
                    </div>
                  </div>
                </Card>

                <div className="space-y-6">
                  {/* Appointment schedules */}
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">Active Appointment Schedules</h3>
                    {citizenshipAppointments.length === 0 ? (
                      <span className="text-xs text-neutral/40 block">
                        No booked appointment slots.
                      </span>
                    ) : (
                      <div className="space-y-2">
                        {citizenshipAppointments.map((apt, idx) => (
                          <div
                            key={idx}
                            className="p-2.5 bg-white/5 border border-white/5 rounded-xl text-xs flex justify-between items-center"
                          >
                            <div>
                              <span className="font-semibold block">{apt.service}</span>
                              <span className="text-[10px] text-neutral/50">{apt.time}</span>
                            </div>
                            <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-[9px] font-bold">
                              BOOKED
                            </span>
                          </div>
                        ))}
                      </div>
                    )}
                  </Card>

                  {/* Tracking */}
                  <Card className="space-y-3">
                    <h3 className="text-sm font-bold text-white">Application Status Tracking</h3>
                    <div className="flex gap-2">
                      <Input
                        placeholder="Enter tracking number (TRK-...)"
                        value={serviceTrackingCode}
                        onChange={(e) => setServiceTrackingCode(e.target.value)}
                        className="flex-1"
                      />
                      <Button
                        onClick={() =>
                          setServiceTrackResult(
                            "Application is currently UNDER_REVIEW. Estimated processing remaining: 1 business day.",
                          )
                        }
                        variant="filled"
                        className="text-xs"
                      >
                        Track
                      </Button>
                    </div>
                    {serviceTrackResult && (
                      <div className="bg-primary/10 border border-primary/20 p-2.5 rounded-xl text-xs text-neutral-light mt-2">
                        {serviceTrackResult}
                      </div>
                    )}
                  </Card>
                </div>
              </div>
            </div>
          )}

          {/* TAB: CITY FINANCE INTELLIGENCE */}
          {activeTab === "/finance" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                <Card className="space-y-3">
                  <span className="text-[10px] text-neutral/50 block font-bold uppercase">
                    Total Collected Revenue
                  </span>
                  <span className="text-xl font-bold text-white">₹105.4 Crore</span>
                  <span className="text-[10px] text-emerald-400 block">
                    +4.8% growth vs last fiscal period
                  </span>
                </Card>
                <Card className="space-y-3">
                  <span className="text-[10px] text-neutral/50 block font-bold uppercase">
                    Total Budget Spent
                  </span>
                  <span className="text-xl font-bold text-white">₹38.5 Crore</span>
                  <span className="text-[10px] text-neutral/40 block">
                    Within standard allocated limits
                  </span>
                </Card>
                <Card className="space-y-3">
                  <span className="text-[10px] text-neutral/50 block font-bold uppercase">
                    Budget Utilization Ratio
                  </span>
                  <span className="text-xl font-bold text-primary-light">85% Ratio</span>
                  <span className="text-[10px] text-neutral/40 block">
                    Debt-to-revenue ratio active at 0.18
                  </span>
                </Card>
              </div>

              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <ChartSkeleton
                  title="Multi-Year Capital Expenditure Timeline"
                  type="bar"
                  metrics={[
                    {
                      label: "Expenditures spent",
                      value: "₹38.5 Cr",
                      change: "Allocations baseline compliant",
                      trend: "up",
                    },
                  ]}
                />
                <Card className="space-y-4">
                  <h3 className="text-sm font-bold text-white">
                    AI Spending & Revenue Projections
                  </h3>
                  <div className="bg-white/5 p-4 rounded-xl text-xs space-y-3">
                    <div>
                      <span className="font-bold text-white block uppercase text-[10px]">
                        Revenue Forecast
                      </span>
                      <p className="text-neutral-light mt-0.5">
                        Projected revenue collections next fiscal quarter is forecasted at ₹113.8
                        Crore.
                      </p>
                    </div>
                    <div className="border-t border-white/5 pt-2">
                      <span className="font-bold text-white block uppercase text-[10px]">
                        Financial Risk Assessment
                      </span>
                      <p className="text-neutral-light mt-0.5">
                        Deficit Risk is currently rated as LOW. Active overspend probability is
                        estimated at 12%.
                      </p>
                    </div>
                  </div>
                </Card>
              </div>
            </div>
          )}

          {/* TAB: URBAN GROWTH INTELLIGENCE */}
          {activeTab === "/urban-growth" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 space-y-4">
                  <h3 className="text-sm font-bold text-white">
                    Sprawl & Population Expansion Map
                  </h3>
                  <div className="h-64 border border-white/10 rounded-xl bg-white/5 flex items-center justify-center text-xs text-neutral/40">
                    Urban Growth expansion coordinates mapping layer.
                  </div>
                </Card>

                <div className="space-y-6">
                  <Card className="space-y-4">
                    <h3 className="text-sm font-bold text-white">
                      AI Sprawl Forecasts & Recommendations
                    </h3>
                    <div className="bg-white/5 p-4 rounded-xl text-xs space-y-3">
                      <div>
                        <span className="font-bold text-white block uppercase text-[10px]">
                          Growth Forecast Rate
                        </span>
                        <span className="text-lg font-bold text-primary-light">
                          7.4% next fiscal period
                        </span>
                      </div>
                      <div className="border-t border-white/5 pt-2">
                        <span className="font-bold text-white block uppercase text-[10px]">
                          Expansion Recommendations
                        </span>
                        <p className="text-neutral-light mt-0.5">
                          Encourage high-density mixed-use development zones along major transit
                          loops.
                        </p>
                      </div>
                    </div>
                  </Card>
                </div>
              </div>
            </div>
          )}

          {/* TAB: RESILIENT CITY PLATFORM */}
          {activeTab === "/resilience" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                <Card className="space-y-3">
                  <span className="text-[10px] text-neutral/50 block font-bold uppercase">
                    Overall Resilience Score
                  </span>
                  <span className="text-xl font-bold text-white">82.5 / 100</span>
                </Card>
                <Card className="space-y-3">
                  <span className="text-[10px] text-neutral/50 block font-bold uppercase">
                    Critical Infrastructure Risk
                  </span>
                  <span className="text-xl font-bold text-emerald-400">LOW Risk</span>
                </Card>
              </div>

              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card className="space-y-4">
                  <h3 className="text-sm font-bold text-white">
                    Disaster Readiness & Redundancy Checklist
                  </h3>
                  <div className="space-y-2 text-xs">
                    <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                      <span>Substation backup battery arrays</span>
                      <span className="text-emerald-400 font-bold">READY</span>
                    </div>
                    <div className="flex justify-between p-2 bg-white/5 rounded border border-white/5">
                      <span>Bypass valves pressure configurations</span>
                      <span className="text-amber-400 font-bold">IN_INSPECTION</span>
                    </div>
                  </div>
                </Card>

                <Card className="space-y-4">
                  <h3 className="text-sm font-bold text-white">AI Risk Forecasts & Mitigations</h3>
                  <div className="bg-white/5 p-4 rounded-xl text-xs space-y-3">
                    <div>
                      <span className="font-bold text-white block uppercase text-[10px]">
                        Flooding Risk Probability
                      </span>
                      <p className="text-neutral-light mt-0.5">
                        32% risk probability of moderate flooding within Ward 4 during peak rainfall
                        seasons.
                      </p>
                    </div>
                    <div className="border-t border-white/5 pt-2">
                      <span className="font-bold text-white block uppercase text-[10px]">
                        Recovery Recommendations
                      </span>
                      <p className="text-neutral-light mt-0.5">
                        Install backup generators for water pumping grids in low-lying zones
                        immediately.
                      </p>
                    </div>
                  </div>
                </Card>
              </div>
            </div>
          )}

          {/* TAB 10: SYSTEM SETTINGS */}
          {activeTab === "/settings" && (
            <Card hoverable={false} className="max-w-xl">
              <h2 className="text-sm font-bold text-white border-b border-white/5 pb-2 mb-4">
                {t("settings")}
              </h2>

              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <span className="text-xs text-neutral-light font-semibold uppercase tracking-wider">
                    High Contrast Contrast mode
                  </span>
                  <Switch checked={false} onChange={() => {}} />
                </div>

                <Select
                  label="Visual Layout Density"
                  value="medium"
                  onChange={() => {}}
                  options={[
                    { label: "Comfortable spacing", value: "comfortable" },
                    { label: "Standard density", value: "medium" },
                    { label: "Compact grid list", value: "compact" },
                  ]}
                />
              </div>
            </Card>
          )}
        </main>
      </div>
    </div>
  );
}
