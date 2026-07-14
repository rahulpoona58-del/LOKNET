// LOKNET Shared Utilities

export class Logger {
  private serviceName: string;

  constructor(serviceName: string) {
    this.serviceName = serviceName.toUpperCase();
  }

  private formatMessage(level: string, message: string): string {
    const timestamp = new Date().toISOString();
    return `[${timestamp}] [${level}] [${this.serviceName}]: ${message}`;
  }

  info(message: string, ...meta: unknown[]): void {
    console.info(this.formatMessage("INFO", message), ...meta);
  }

  warn(message: string, ...meta: unknown[]): void {
    console.warn(this.formatMessage("WARN", message), ...meta);
  }

  error(message: string, error?: unknown): void {
    console.error(this.formatMessage("ERROR", message), error || "");
  }

  debug(message: string, ...meta: unknown[]): void {
    if (process.env.NODE_ENV !== "production") {
      console.debug(this.formatMessage("DEBUG", message), ...meta);
    }
  }
}

// SHA-256 string hasher for verifying files/evidence hashes
export async function computeHash(content: string): Promise<string> {
  const encoder = new TextEncoder();
  const data = encoder.encode(content);
  const hashBuffer = await crypto.subtle.digest("SHA-256", data);
  const hashArray = Array.from(new Uint8Array(hashBuffer));
  return hashArray.map((b) => b.toString(16).padStart(2, "0")).join("");
}

// Geospatial Helpers: Haversine Distance (returns distance in km between two coords)
export function getHaversineDistance(
  lat1: number,
  lon1: number,
  lat2: number,
  lon2: number
): number {
  const R = 6371; // Radius of Earth in km
  const dLat = ((lat2 - lat1) * Math.PI) / 180;
  const dLon = ((lon2 - lon1) * Math.PI) / 180;
  
  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos((lat1 * Math.PI) / 180) *
      Math.cos((lat2 * Math.PI) / 180) *
      Math.sin(dLon / 2) *
      Math.sin(dLon / 2);
      
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  return R * c;
}

// Date Formatters
export function formatDate(isoString: string): string {
  try {
    const date = new Date(isoString);
    return date.toLocaleDateString("en-IN", {
      day: "2-digit",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
      timeZone: "Asia/Kolkata",
    });
  } catch (_e) {
    return isoString;
  }
}
