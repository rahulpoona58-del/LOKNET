"use client";

import React, { useState } from "react";
import { Activity, Heart, ShieldAlert } from "lucide-react";
import { Button } from "../Button";

interface Cesium3DMapProps {
  showPipelines?: boolean;
  showTrees?: boolean;
  showHospitals?: boolean;
  lodLevel?: "LOD1" | "LOD2" | "LOD3";
}

export const Cesium3DMap: React.FC<Cesium3DMapProps> = ({
  showPipelines = true,
  showTrees = true,
  showHospitals = true,
  lodLevel: initialLod = "LOD2",
}) => {
  const [lod, setLod] = useState<"LOD1" | "LOD2" | "LOD3">(initialLod);
  const [activeLayers, setActiveLayers] = useState({
    pipelines: showPipelines,
    trees: showTrees,
    hospitals: showHospitals,
    buildings: true,
  });

  const toggleLayer = (layer: keyof typeof activeLayers) => {
    setActiveLayers((prev) => ({ ...prev, [layer]: !prev[layer] }));
  };

  return (
    <div className="relative w-full h-[500px] rounded-2xl overflow-hidden border border-white/10 shadow-glass glass-panel bg-slate-950">
      {/* 3D Wireframe/Grid perspective simulator (Mocking Cesium Canvas) */}
      <div
        className="absolute inset-0 opacity-15 pointer-events-none"
        style={{
          backgroundImage:
            "linear-gradient(45deg, #1e293b 25%, transparent 25%), linear-gradient(-45deg, #1e293b 25%, transparent 25%), linear-gradient(45deg, transparent 75%, #1e293b 75%), linear-gradient(-45deg, transparent 75%, #1e293b 75%)",
          backgroundSize: "40px 40px",
          backgroundPosition: "0 0, 0 20px, 20px -20px, -20px 0px",
        }}
      />

      {/* Mock 3D Isometric Buildings */}
      <svg className="absolute inset-0 w-full h-full opacity-65 pointer-events-none fill-slate-800/80 stroke-primary/30 stroke-[1]" viewBox="0 0 800 500">
        {activeLayers.buildings && (
          <>
            {/* LOD 1: Boxes, LOD 2: Standard Extruded, LOD 3: Textured details */}
            {lod === "LOD1" ? (
              <>
                <rect x="150" y="200" width="80" height="150" rx="4" />
                <rect x="300" y="150" width="100" height="220" rx="4" />
                <rect x="500" y="220" width="90" height="130" rx="4" />
              </>
            ) : (
              <>
                {/* 3D Extruded Buildings - isometric polygons */}
                {/* Building A */}
                <polygon points="150,300 230,300 200,260 120,260" />
                <polygon points="120,260 200,260 200,150 120,150" />
                <polygon points="200,260 230,300 230,190 200,150" />
                {/* Building B */}
                <polygon points="350,380 470,380 430,330 310,330" />
                <polygon points="310,330 430,330 430,200 310,200" className="fill-slate-700/80" />
                <polygon points="430,330 470,380 470,250 430,200" className="fill-slate-900/80" />
              </>
            )}
          </>
        )}
      </svg>

      {/* Mock Underground Pipelines (Utility network layer) */}
      {activeLayers.pipelines && (
        <svg className="absolute inset-0 w-full h-full opacity-70 pointer-events-none stroke-cyan-400 stroke-[3] fill-none stroke-dasharray-[6]" viewBox="0 0 800 500">
          <path d="M 120,260 L 310,330 L 450,220" />
          <path d="M 200,150 L 310,330" className="stroke-indigo-400" />
          {/* Pulsing leakage alert dome indicator */}
          <circle cx="310" cy="330" r="16" className="stroke-red-500 fill-red-500/20 stroke-[1.5] animate-ping" />
        </svg>
      )}

      {/* Mock Vegetation/Trees */}
      {activeLayers.trees && (
        <div className="absolute inset-0 pointer-events-none">
          <div className="absolute top-[280px] left-[260px] w-4 h-4 bg-emerald-500/80 rounded-full border border-emerald-400/50" />
          <div className="absolute top-[320px] left-[180px] w-3 h-3 bg-emerald-500/80 rounded-full border border-emerald-400/50" />
          <div className="absolute top-[210px] left-[480px] w-5 h-5 bg-emerald-500/80 rounded-full border border-emerald-400/50" />
        </div>
      )}

      {/* Mock Hospitals/Schools */}
      {activeLayers.hospitals && (
        <div className="absolute top-[180px] left-[340px] p-1.5 bg-surface-dark/95 border border-red-500/30 rounded-lg text-[10px] text-white flex items-center space-x-1 shadow-glass z-10 pointer-events-auto">
          <Heart className="w-3.5 h-3.5 text-red-400 fill-red-400/25" />
          <span>General Hospital</span>
        </div>
      )}

      {/* Cesium Control overlay */}
      <div className="absolute top-4 left-4 z-10 space-y-2">
        <div className="glass-panel rounded-xl p-3 flex flex-col space-y-1">
          <span className="text-[10px] font-bold text-white uppercase tracking-wider">Cesium 3D Twin Viewport</span>
          <span className="text-[11px] text-neutral-light">Detailing: Buildings, Grids, Pipelines</span>
          <div className="flex items-center space-x-1.5 mt-2">
            <span className="text-[9px] text-neutral font-semibold">LOD Level:</span>
            {(["LOD1", "LOD2", "LOD3"] as const).map((l) => (
              <button
                key={l}
                onClick={() => setLod(l)}
                className={`px-1.5 py-0.5 rounded text-[8px] font-bold transition-all ${
                  lod === l ? "bg-primary text-white" : "bg-white/5 text-neutral-light hover:bg-white/10"
                }`}
              >
                {l}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Toggle layer options */}
      <div className="absolute bottom-4 left-4 z-10 flex space-x-2">
        <Button
          variant={activeLayers.pipelines ? "filled" : "glass"}
          size="sm"
          className="text-xs"
          onClick={() => toggleLayer("pipelines")}
        >
          <Activity className="w-3.5 h-3.5 mr-1" />
          Pipelines
        </Button>
        <Button
          variant={activeLayers.trees ? "filled" : "glass"}
          size="sm"
          className="text-xs"
          onClick={() => toggleLayer("trees")}
        >
          Trees
        </Button>
        <Button
          variant={activeLayers.hospitals ? "filled" : "glass"}
          size="sm"
          className="text-xs"
          onClick={() => toggleLayer("hospitals")}
        >
          Hospitals
        </Button>
      </div>

      {/* Alarm Warning Status */}
      <div className="absolute top-4 right-4 z-10">
        <div className="glass-panel rounded-xl p-2.5 bg-red-950/40 border border-red-500/30 flex items-center space-x-2 animate-pulse">
          <ShieldAlert className="w-4 h-4 text-red-400" />
          <span className="text-[10px] font-bold text-red-200">1 Pipeline Leak Detected</span>
        </div>
      </div>
    </div>
  );
};
