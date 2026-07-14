"use client";

import React, { useState } from "react";
import { Plus, MapPin, Compass } from "lucide-react";
import { Button } from "../Button";

interface MapMarker {
  id: string;
  lat: number;
  lng: number;
  label: string;
  category: string;
}

interface MapboxMapProps {
  markers?: MapMarker[];
  onMarkerAdd?: (marker: Omit<MapMarker, "id">) => void;
  geofences?: { id: string; name: string; polygon: number[][] }[];
  routingActive?: boolean;
}

export const MapboxMap: React.FC<MapboxMapProps> = ({
  markers = [],
  onMarkerAdd,
  geofences = [],
  routingActive = false,
}) => {
  const [zoom, setZoom] = useState(13);
  const [center, setCenter] = useState({ lat: 12.9716, lng: 77.5946 }); // Default Bengaluru

  const handleAddIssueClick = () => {
    if (onMarkerAdd) {
      onMarkerAdd({
        lat: center.lat + (Math.random() - 0.5) * 0.01,
        lng: center.lng + (Math.random() - 0.5) * 0.01,
        label: "New Reported Civic Leakage",
        category: "WATER",
      });
    }
  };

  return (
    <div className="relative w-full h-[500px] rounded-2xl overflow-hidden border border-white/10 shadow-glass glass-panel bg-slate-950">
      {/* Map Grid Canvas Background (Mocking Mapbox tileset) */}
      <div className="absolute inset-0 opacity-20 pointer-events-none bg-[radial-gradient(#1e3a8a_1.5px,transparent_1.5px)] [background-size:24px_24px]" />

      {/* Mock Road Network */}
      <svg className="absolute inset-0 w-full h-full opacity-35 pointer-events-none stroke-blue-500 stroke-[1.5]" viewBox="0 0 800 500">
        <path d="M 0,100 L 800,100" />
        <path d="M 0,350 L 800,350" />
        <path d="M 200,0 L 200,500" />
        <path d="M 600,0 L 600,500" />
        <path d="M 100,50 Q 400,250 700,450" className={routingActive ? "stroke-emerald-400 stroke-2 animate-pulse" : "stroke-blue-400"} />
      </svg>

      {/* Mock Geofence Polygons */}
      <svg className="absolute inset-0 w-full h-full opacity-40 pointer-events-none fill-red-500/20 stroke-red-500 stroke-[1]" viewBox="0 0 800 500">
        {geofences.map((g) => (
          <polygon key={g.id} points="250,150 400,120 450,220 300,250" />
        ))}
      </svg>

      {/* Centered Target Crosshair */}
      <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
        <div className="w-6 h-6 border-2 border-primary-light/50 rounded-full flex items-center justify-center">
          <div className="w-1.5 h-1.5 bg-primary-light rounded-full" />
        </div>
      </div>

      {/* Map Control Layers overlay */}
      <div className="absolute top-4 left-4 z-10 space-y-2">
        <div className="glass-panel rounded-xl p-3 flex flex-col space-y-1">
          <span className="text-[10px] font-bold text-white uppercase tracking-wider">Mapbox 2.5D Viewport</span>
          <span className="text-[11px] text-neutral-light">Lat: {center.lat.toFixed(4)} | Lng: {center.lng.toFixed(4)}</span>
          <span className="text-[11px] text-neutral-light">Zoom: {zoom}</span>
        </div>
      </div>

      {/* Interaction Controls */}
      <div className="absolute bottom-4 right-4 z-10 flex flex-col space-y-2">
        <Button variant="glass" className="p-2" onClick={() => setZoom(Math.min(zoom + 1, 18))} aria-label="Zoom in">
          <Plus className="w-4 h-4" />
        </Button>
        <Button variant="glass" className="p-2" onClick={() => setZoom(Math.max(zoom - 1, 10))} aria-label="Zoom out">
          <span className="text-lg font-bold leading-none">-</span>
        </Button>
        <Button variant="glass" className="p-2" onClick={() => setCenter({ lat: 12.9716, lng: 77.5946 })} aria-label="Recenter map">
          <Compass className="w-4 h-4 text-accent-light" />
        </Button>
      </div>

      <div className="absolute bottom-4 left-4 z-10">
        {onMarkerAdd && (
          <Button variant="filled" className="glow-primary text-xs" onClick={handleAddIssueClick}>
            <MapPin className="w-3.5 h-3.5 mr-1.5" />
            Report Issue at Center
          </Button>
        )}
      </div>

      {/* Interactive Markers */}
      <div className="absolute inset-0 pointer-events-none">
        {markers.map((m, idx) => (
          <div
            key={m.id || idx}
            className="absolute p-1 bg-surface-dark border border-white/20 rounded-lg text-[10px] text-white flex items-center space-x-1 shadow-glass pointer-events-auto cursor-pointer"
            style={{
              top: `${150 + idx * 80}px`,
              left: `${300 + idx * 120}px`,
            }}
          >
            <div className="w-2.5 h-2.5 rounded-full bg-accent" />
            <span>{m.label} ({m.category})</span>
          </div>
        ))}
      </div>
    </div>
  );
};
