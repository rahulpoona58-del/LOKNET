// Map Synchronization Manager for LOKNET
// Synchronizes camera state between Mapbox GL (2D/2.5D) and CesiumJS (3D) viewports

export interface CameraState {
  latitude: number;
  longitude: number;
  zoom: number;
  bearing: number;
  pitch: number;
}

type SyncCallback = (state: CameraState) => void;

export class MapSyncManager {
  private listeners: Set<SyncCallback> = new Set();
  private currentState: CameraState;

  constructor(initialState?: CameraState) {
    this.currentState = initialState || {
      latitude: 12.9716,
      longitude: 77.5946,
      zoom: 13,
      bearing: 0,
      pitch: 0,
    };
  }

  // Register viewport listeners
  subscribe(callback: SyncCallback): () => void {
    this.listeners.add(callback);
    callback(this.currentState);
    return () => {
      this.listeners.delete(callback);
    };
  }

  // Update camera state from Mapbox
  updateFromMapbox(state: Partial<CameraState>): void {
    const updated = { ...this.currentState, ...state };
    if (JSON.stringify(updated) !== JSON.stringify(this.currentState)) {
      this.currentState = updated;
      this.notify();
    }
  }

  // Update camera state from CesiumJS
  updateFromCesium(state: Partial<CameraState>): void {
    const updated = { ...this.currentState, ...state };
    if (JSON.stringify(updated) !== JSON.stringify(this.currentState)) {
      this.currentState = updated;
      this.notify();
    }
  }

  private notify(): void {
    this.listeners.forEach((callback) => callback(this.currentState));
  }

  getCurrentState(): CameraState {
    return this.currentState;
  }
}
