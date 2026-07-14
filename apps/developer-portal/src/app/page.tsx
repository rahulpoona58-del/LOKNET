"use client";

import React, { useState } from "react";
import { Database, Key, ExternalLink, Download, Code, Play, RefreshCw, BarChart2, Bell } from "lucide-react";
import { Card, Button, Input } from "@loknet/ui";

export default function DeveloperPortalPage() {
  const [apiKey, setApiKey] = useState("");
  const [showKey, setShowKey] = useState(false);
  const [webhookUrl, setWebhookUrl] = useState("https://api.yourdomain.com/webhook");
  const [selectedLanguage, setSelectedLanguage] = useState("typescript");
  const [explorerEndpoint, setExplorerEndpoint] = useState("/api/v1/gis/search/radius");
  const [explorerMethod, setExplorerMethod] = useState("GET");
  const [explorerOutput, setExplorerOutput] = useState<any>(null);
  const [loadingExplorer, setLoadingExplorer] = useState(false);

  const generateKey = () => {
    const key = "lk_live_" + Math.random().toString(36).substring(2, 15) + Math.random().toString(36).substring(2, 15);
    setApiKey(key);
    setShowKey(true);
  };

  const handleTestExplorer = () => {
    setLoadingExplorer(true);
    setTimeout(() => {
      setLoadingExplorer(false);
      if (explorerEndpoint === "/api/v1/gis/search/radius") {
        setExplorerOutput({
          status: "success",
          count: 2,
          results: [
            { id: "complaint-101", title: "Water Pipe Leakage", lat: 12.9716, lng: 77.5946 },
            { id: "complaint-102", title: "Pothole on Main Road", lat: 12.9722, lng: 77.5950 }
          ]
        });
      } else if (explorerEndpoint === "/api/v1/gis/geofence/verify") {
        setExplorerOutput({
          inside_geofence: true,
          matched_fences: [
            { id: "fence-silkboard", name: "Silk Board Traffic Zone", category: "TRAFFIC" }
          ]
        });
      } else {
        setExplorerOutput({
          distance_km: 5.4,
          duration_minutes: 12,
          route_line: "LineString([[77.5946, 12.9716], [77.6244, 12.9176]])"
        });
      }
    }, 800);
  };

  const sdkTemplates: Record<string, string> = {
    typescript: `import { LoknetClient } from "@loknet/sdk";\n\nconst client = new LoknetClient({\n  apiKey: "YOUR_API_KEY"\n});\n\nconst results = await client.gis.searchRadius({\n  latitude: 12.9716,\n  longitude: 77.5946,\n  radiusMeters: 500\n});\nconsole.log(results);`,
    python: `from loknet import LoknetClient\n\nclient = LoknetClient(api_key="YOUR_API_KEY")\n\nresults = client.gis.search_radius(\n    latitude=12.9716,\n    longitude=77.5946,\n    radius_meters=500\n)\nprint(results)`,
    golang: `package main\n\nimport (\n\t"context"\n\t"fmt"\n\t"github.com/loknet/sdk-go"\n)\n\nfunc main() {\n\tclient := sdk.NewClient("YOUR_API_KEY")\n\tresults, _ := client.GIS.SearchRadius(context.Background(), 12.9716, 77.5946, 500)\n\tfmt.Println(results)\n}`
  };

  return (
    <div className="min-h-screen bg-background-dark text-white p-6 max-w-5xl mx-auto space-y-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between border-b border-white/10 pb-6 gap-4">
        <div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-primary-light to-accent-light bg-clip-text text-transparent">
            LOKNET Open Data & Developer Platform
          </h1>
          <p className="text-xs text-neutral/60 mt-1">
            Access secure GraphQL/REST gateways, configure webhook subscriptions, and generate mock SDK builds.
          </p>
        </div>
        <div className="flex space-x-2">
          <Button variant="tonal" size="sm" onClick={() => window.open("http://localhost:8000/docs", "_blank")}>
            <ExternalLink className="w-4 h-4 mr-1.5" />
            Interactive Swagger API
          </Button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Left Columns */}
        <div className="md:col-span-2 space-y-6">
          
          {/* API Key management */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-2 flex items-center">
              <Key className="w-4 h-4 text-primary-light mr-1.5" />
              Developer Access Tokens
            </h3>
            <p className="text-xs text-neutral/60 mb-4">
              Authorize API integration logs and SDK queries using your secret live developer token.
            </p>

            <div className="flex space-x-2 mb-4">
              <Button variant="filled" className="text-xs" onClick={generateKey}>
                Generate Token
              </Button>
            </div>

            {showKey && (
              <Input
                label="Your Secret Token (Keep secret)"
                value={apiKey}
                readOnly
                onClick={(e) => (e.target as HTMLInputElement).select()}
              />
            )}
          </Card>

          {/* API Explorer Sandbox */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-2 flex items-center">
              <Play className="w-4 h-4 text-emerald-400 mr-1.5" />
              API Sandbox Explorer
            </h3>
            <p className="text-xs text-neutral/60 mb-4">
              Execute test requests inside the isolated city simulation environment.
            </p>

            <div className="grid grid-cols-3 gap-3 mb-4">
              <div className="col-span-1">
                <label className="text-[10px] text-neutral/60 block mb-1">Method</label>
                <select 
                  value={explorerMethod} 
                  onChange={(e) => setExplorerMethod(e.target.value)}
                  className="w-full bg-white/5 border border-white/10 rounded px-2 py-1.5 text-xs text-white"
                >
                  <option value="GET">GET</option>
                  <option value="POST">POST</option>
                </select>
              </div>
              <div className="col-span-2">
                <label className="text-[10px] text-neutral/60 block mb-1">API Endpoint</label>
                <select 
                  value={explorerEndpoint} 
                  onChange={(e) => setExplorerEndpoint(e.target.value)}
                  className="w-full bg-white/5 border border-white/10 rounded px-2 py-1.5 text-xs text-white"
                >
                  <option value="/api/v1/gis/search/radius">/api/v1/gis/search/radius (GET)</option>
                  <option value="/api/v1/gis/geofence/verify">/api/v1/gis/geofence/verify (POST)</option>
                  <option value="/api/v1/gis/routing/calculate">/api/v1/gis/routing/calculate (POST)</option>
                </select>
              </div>
            </div>

            <Button variant="filled" className="text-xs w-full justify-center" onClick={handleTestExplorer}>
              {loadingExplorer ? (
                <RefreshCw className="w-4 h-4 animate-spin mr-1.5" />
              ) : (
                <Play className="w-4 h-4 mr-1.5" />
              )}
              Execute Sandbox Request
            </Button>

            {explorerOutput && (
              <div className="mt-4 p-3 bg-black/40 border border-white/5 rounded-lg">
                <span className="text-[10px] text-neutral/40 block mb-1">Response Payload</span>
                <pre className="text-[11px] text-emerald-400 overflow-x-auto">
                  {JSON.stringify(explorerOutput, null, 2)}
                </pre>
              </div>
            )}
          </Card>

          {/* SDK Template Generator */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-2 flex items-center">
              <Code className="w-4 h-4 text-purple-400 mr-1.5" />
              Multi-Language SDK Templates
            </h3>
            <p className="text-xs text-neutral/60 mb-4">
              Integrate city coordinates, projects, and AQI telemetry using auto-configured code templates.
            </p>

            <div className="flex space-x-2 mb-4 border-b border-white/10 pb-2">
              {["typescript", "python", "golang"].map((lang) => (
                <button
                  key={lang}
                  onClick={() => setSelectedLanguage(lang)}
                  className={`text-xs px-3 py-1 rounded-md transition ${
                    selectedLanguage === lang ? "bg-primary-light text-white font-bold" : "text-neutral/60 hover:text-white"
                  }`}
                >
                  {lang.toUpperCase()}
                </button>
              ))}
            </div>

            <div className="p-3 bg-black/30 border border-white/5 rounded-lg">
              <pre className="text-[11px] text-neutral/80 font-mono overflow-x-auto">
                {sdkTemplates[selectedLanguage]}
              </pre>
            </div>
          </Card>
        </div>

        {/* Right Column: Webhooks & Analytics */}
        <div className="space-y-6">
          
          {/* Rate Limits & Usage */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-3 flex items-center">
              <BarChart2 className="w-4 h-4 text-amber-400 mr-1.5" />
              API Usage & Rate Limits
            </h3>
            <div className="space-y-3">
              <div>
                <span className="text-[10px] text-neutral/40 block">Current Daily Requests</span>
                <span className="text-lg font-bold text-white">4,281 / 50,000</span>
              </div>
              <div>
                <span className="text-[10px] text-neutral/40 block">Active Rate Limit tier</span>
                <span className="text-xs text-amber-400 font-bold">60 requests / minute</span>
              </div>
              <div className="w-full bg-white/5 rounded-full h-1.5 mt-1">
                <div className="bg-primary-light h-1.5 rounded-full" style={{ width: "8.5%" }}></div>
              </div>
            </div>
          </Card>

          {/* Webhooks Subscription */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-2 flex items-center">
              <Bell className="w-4 h-4 text-pink-400 mr-1.5" />
              Webhook Triggers
            </h3>
            <p className="text-xs text-neutral/60 mb-4">
              Register callback endpoints to receive instant alerts (e.g. SOS alarms, high AQI values).
            </p>

            <Input
              label="Payload Delivery URL"
              value={webhookUrl}
              onChange={(e) => setWebhookUrl(e.target.value)}
            />

            <Button variant="tonal" className="text-xs mt-3 w-full justify-center">
              Save Webhook Configuration
            </Button>
          </Card>

          {/* Datasets */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-4 flex items-center">
              <Database className="w-4 h-4 text-amber-400 mr-1.5" />
              GeoJSON Datasets
            </h3>
            <div className="space-y-3">
              {[
                { name: "Road Networks", size: "14.2 MB", count: "1,250 Segments" },
                { name: "Project Coordinates", size: "450 KB", count: "12 sites" },
                { name: "AQI Monitors", size: "24 KB", count: "4 sites" },
              ].map((d, index) => (
                <div key={index} className="p-3 bg-white/5 border border-white/5 rounded-xl flex items-center justify-between">
                  <div>
                    <span className="text-xs font-semibold text-white block">{d.name}</span>
                    <span className="text-[10px] text-neutral/50 block mt-0.5">{d.count} | {d.size}</span>
                  </div>
                  <Button variant="tonal" className="p-2" aria-label={`Download ${d.name}`}>
                    <Download className="w-3.5 h-3.5 text-neutral-light" />
                  </Button>
                </div>
              ))}
            </div>
          </Card>

          {/* API Catalog & Versioning Selector */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-3 flex items-center">
              <Database className="w-4 h-4 text-primary-light mr-1.5" />
              API Catalog & Versioning Selector
            </h3>
            <div className="space-y-3 text-xs">
              <div className="flex gap-2 mb-2">
                <select className="bg-white/5 border border-white/10 rounded px-2.5 py-1 text-xs text-white">
                  <option value="v1.0">v1.0.0 (Stable)</option>
                  <option value="v2.0">v2.0.0-rc1</option>
                </select>
              </div>

              {[
                { endpoint: "/api/v1/translate", method: "POST", desc: "Indian languages translation loop" },
                { endpoint: "/trust/projects/{id}/timeline", method: "GET", desc: "Project timeline comparison" },
                { endpoint: "/api-marketplace/predictions", method: "GET", desc: "Marketplace recommendation analytics" }
              ].map((api, idx) => (
                <div key={idx} className="p-2.5 bg-white/5 border border-white/5 rounded-xl space-y-1">
                  <div className="flex justify-between font-bold">
                    <span className="text-primary-light font-mono">{api.endpoint}</span>
                    <span className="text-[9px] uppercase font-bold px-1.5 py-0.5 bg-white/10 rounded">{api.method}</span>
                  </div>
                  <p className="text-[10px] text-neutral/60">{api.desc}</p>
                </div>
              ))}
            </div>
          </Card>

          {/* AI Recommendations & Summaries */}
          <Card hoverable={false}>
            <h3 className="text-sm font-bold text-white mb-2 flex items-center">
              <Key className="w-4 h-4 text-purple-400 mr-1.5" />
              AI Recommendations & Docs Summaries
            </h3>
            <div className="bg-purple-500/10 border border-purple-500/20 p-3 rounded-xl text-xs space-y-2">
              <span className="font-bold text-purple-400 block uppercase text-[10px]">Recommended Endpoint</span>
              <p className="font-semibold text-white">/api/v1/gis/search/radius</p>
              <p className="text-[10px] text-neutral-light italic">{"Highly matched with your current mapping requirements."}</p>
              <span className="font-bold block text-white text-[10px] mt-2">AI Summary: /api/v1/translate</span>
              <p className="text-[10px] text-neutral-light">{"Translates input queries into 10 Indian regional languages."}</p>
            </div>
          </Card>

        </div>
      </div>
    </div>
  );
}
