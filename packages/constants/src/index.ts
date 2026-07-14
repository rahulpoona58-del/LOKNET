// LOKNET Global Shared Constants

export const API_ENDPOINTS = {
  GATEWAY: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",
  AUTH: "http://localhost:8001",
  GIS: "http://localhost:8002",
  TWIN_WS: "ws://localhost:8003",
};

export const DEFAULT_MAP_CENTER: [number, number] = [77.5946, 12.9716]; // Bengaluru Coords
export const DEFAULT_MAP_ZOOM = 12;

export const PAGINATION = {
  DEFAULT_PAGE: 1,
  DEFAULT_LIMIT: 10,
  MAX_LIMIT: 100,
};

export const CATEGORIES = [
  { id: "WATER", label: "Water & Sanitation" },
  { id: "ELECTRICITY", label: "Electricity & Grid" },
  { id: "TRAFFIC", label: "Road Safety & Traffic" },
  { id: "WASTE", label: "Waste Management" },
  { id: "ROADS", label: "Road Potholes & Construction" },
  { id: "DISASTER", label: "Disaster Response" },
] as const;
