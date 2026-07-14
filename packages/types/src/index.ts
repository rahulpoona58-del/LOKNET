// LOKNET Type Definitions

export type UserRole =
  | "CITIZEN"
  | "GOVERNMENT_DEPARTMENT"
  | "NGO"
  | "RESEARCHER"
  | "ADMINISTRATOR"
  | "DEVELOPER"
  | "MODERATOR";

export interface User {
  id: string;
  email: string;
  fullName: string;
  role: UserRole;
  isVerified: boolean;
  twoFactorEnabled: boolean;
  createdAt: string;
  updatedAt: string;
}

export interface UserSession {
  sessionId: string;
  userId: string;
  deviceInfo: string;
  ipAddress: string;
  createdAt: string;
  expiresAt: string;
}

export interface AuditLog {
  id: string;
  userId?: string;
  action: string;
  resource: string;
  resourceId?: string;
  ipAddress: string;
  userAgent: string;
  timestamp: string;
}

// Accountability & Transparency Pipeline Models
export interface Announcement {
  id: string;
  title: string;
  ministry: string;
  announcedDate: string;
  sourceUrl: string;
  details: string;
}

export interface Budget {
  id: string;
  projectId: string;
  allocatedAmount: number;
  spentAmount: number;
  currency: string;
  financialYear: string;
  auditorRemarks?: string;
}

export interface ProjectTimeline {
  plannedStartDate: string;
  plannedEndDate: string;
  actualStartDate?: string;
  actualEndDate?: string;
  milestones: {
    id: string;
    title: string;
    targetDate: string;
    completedDate?: string;
    status: "PENDING" | "IN_PROGRESS" | "COMPLETED";
  }[];
}

export interface Project {
  id: string;
  title: string;
  description: string;
  announcementId?: string;
  departmentId: string;
  timeline: ProjectTimeline;
  currentProgressPercent: number;
  status: "PROPOSED" | "TENDERED" | "ACTIVE" | "COMPLETED" | "DELAYED";
  locationGeoJSON?: {
    type: "Point" | "Polygon";
    coordinates: number[] | number[][][];
  };
}

export interface CitizenEvidence {
  id: string;
  complaintId: string;
  submittedBy: string;
  mediaUrl: string;
  mediaType: "IMAGE" | "VIDEO" | "DOCUMENT";
  gpsLatitude: number;
  gpsLongitude: number;
  timestamp: string;
}

export interface OfficialEvidence {
  id: string;
  projectId: string;
  submittedBy: string;
  mediaUrl: string;
  mediaType: "IMAGE" | "VIDEO" | "DOCUMENT";
  timestamp: string;
}

export interface AISummary {
  id: string;
  targetId: string; // Project or Complaint ID
  targetType: "PROJECT" | "COMPLAINT";
  summaryText: string;
  confidenceScore: number;
  anomaliesDetected: string[];
  lastUpdated: string;
}

// Incident & GeoSpatial Models
export interface Complaint {
  id: string;
  citizenId: string;
  title: string;
  description: string;
  category: "WATER" | "ELECTRICITY" | "TRAFFIC" | "WASTE" | "ROADS" | "DISASTER";
  status: "SUBMITTED" | "ASSIGNED" | "IN_RESOLVING" | "RESOLVED" | "REJECTED";
  latitude: number;
  longitude: number;
  evidence: CitizenEvidence[];
  createdAt: string;
  updatedAt: string;
}

export interface Geofence {
  id: string;
  name: string;
  boundaryGeoJSON: {
    type: "Polygon";
    coordinates: number[][][];
  };
  category: "HAZARD" | "CONSTRUCTION" | "MUNICIPAL_ZONE";
  isActive: boolean;
}

// Telemetry & Metrics Models
export interface IoTTelemetry {
  sensorId: string;
  sensorType: "AIR_QUALITY" | "WATER_LEVEL" | "TRAFFIC_FLOW" | "GRID_LOAD";
  value: number;
  unit: string;
  timestamp: string;
}
