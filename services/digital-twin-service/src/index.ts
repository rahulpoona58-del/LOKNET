import * as http from "http";
import { WebSocketServer, WebSocket } from "ws";
import { createClient } from "redis";
import { Logger } from "@loknet/utils";

const logger = new Logger("digital-twin-service");
const PORT = process.env.PORT ? parseInt(process.env.PORT) : 8003;
const REDIS_URL = process.env.REDIS_URL || "redis://localhost:6379/0";

// Simulation registries and parameters
interface SimulationState {
  id: string;
  type: string;
  status: string; // IDLE, RUNNING, COMPLETED
  params: any;
  result?: {
    scenarioPrediction: string;
    impactAnalysis: string;
    recommendations: string[];
    simulatedTelemetry: any[];
  };
}

const activeSimulations: Record<string, SimulationState> = {};

function runSimulationEngine(type: string, params: any): SimulationState {
  const simId = `sim-${type.toLowerCase()}-${Date.now()}`;
  
  let scenarioPrediction = "";
  let impactAnalysis = "";
  let recommendations: string[] = [];
  let simulatedTelemetry: any[] = [];

  const baseLat = params.latitude || 12.9716;
  const baseLng = params.longitude || 77.5946;

  switch (type.toUpperCase()) {
    case "TRAFFIC":
      scenarioPrediction = "Traffic congestion bottleneck predicted on Silk Board junction within next 20 minutes.";
      impactAnalysis = "Average travel velocity expected to decline by 34% across primary highway segments.";
      recommendations = [
        "Dynamically increase green light signal duration by 45 seconds on north corridor.",
        "Reroute commercial transit fleet to outer ring expressway."
      ];
      simulatedTelemetry = [
        { type: "CONGESTION_LEVEL", lat: baseLat, lng: baseLng, value: 85.0 },
        { type: "AVG_SPEED_KPH", lat: baseLat + 0.005, lng: baseLng - 0.002, value: 12.4 }
      ];
      break;

    case "FLOOD":
      scenarioPrediction = "High rainfall scenario projects 0.8 meter water accumulation in low-lying sectors.";
      impactAnalysis = "Severe flood risk detected for 14 basement properties and 3 electrical sub-stations.";
      recommendations = [
        "Activate high-capacity storm water pumps in Zone 2 immediately.",
        "Issue citizen alerts to evacuate sub-level garages."
      ];
      simulatedTelemetry = [
        { type: "WATER_HEIGHT_METERS", lat: baseLat, lng: baseLng, value: 0.8 },
        { type: "PUMP_FLOW_LPS", lat: baseLat - 0.008, lng: baseLng + 0.004, value: 1200.0 }
      ];
      break;

    case "ENERGY":
      scenarioPrediction = "Peak load demands suggest grid instability warning on Central Substation between 18:00 - 20:00.";
      impactAnalysis = "Transformer core temperatures projected to reach 89.2°C, increasing core degradation risk.";
      recommendations = [
        "Dispatch 8.5MW from utility battery reserves to support localized grids.",
        "Initiate remote HVAC load optimization across commercial registers."
      ];
      simulatedTelemetry = [
        { type: "GRID_LOAD_MW", lat: baseLat, lng: baseLng, value: 142.5 },
        { type: "BATTERY_RESERVE_PERCENT", lat: baseLat + 0.012, lng: baseLng - 0.015, value: 45.0 }
      ];
      break;

    case "WATER":
      scenarioPrediction = "Pressure drop predicted across main distribution pipeline segment under high demand scenario.";
      impactAnalysis = "Estimated water pressure index falls below 20 PSI in high-elevation residential sectors.";
      recommendations = [
        "Adjust throttle valves at Sector 4 pumping plant to re-stabilize hydraulic pressure.",
        "Isolate secondary supply pipeline to check for underlying micro-leakage risks."
      ];
      simulatedTelemetry = [
        { type: "PIPELINE_PRESSURE_PSI", lat: baseLat, lng: baseLng, value: 18.2 },
        { type: "TURBIDITY_NTU", lat: baseLat - 0.002, lng: baseLng + 0.008, value: 1.2 }
      ];
      break;

    case "CROWD":
      scenarioPrediction = "Crowd density models forecast high congestion clusters near city stadium gate exit doors.";
      impactAnalysis = "Pedestrian density is projected to reach 5.4 people per square meter, exceeding safety limits.";
      recommendations = [
        "Open auxiliary stadium exit gates to double pedestrian throughput capacity.",
        "Deploy safety personnel checkpoints to stagger exit intervals."
      ];
      simulatedTelemetry = [
        { type: "PEDESTRIAN_DENSITY_SQM", lat: baseLat, lng: baseLng, value: 5.4 },
        { type: "EXIT_THROUGHPUT_PPM", lat: baseLat + 0.001, lng: baseLng - 0.001, value: 120.0 }
      ];
      break;

    case "EVACUATION":
      scenarioPrediction = "Simulated emergency exit times indicate a bottleneck in the central commercial district corridors.";
      impactAnalysis = "Total evacuation clearance duration calculated at 28 minutes under current pathway obstructions.";
      recommendations = [
        "Clear active vehicle parking spots on critical evacuation routes.",
        "Publish dynamic green arrows on all digital city signage directions."
      ];
      simulatedTelemetry = [
        { type: "EVACUATION_PROGRESS_PERCENT", lat: baseLat, lng: baseLng, value: 65.0 },
        { type: "CLEARANCE_DURATION_MINUTES", lat: baseLat - 0.005, lng: baseLng - 0.005, value: 28.0 }
      ];
      break;

    case "STRESS":
      scenarioPrediction = "High heavy-vehicle traffic density models calculate a peak load warning on Central Flyover bridge.";
      impactAnalysis = "Structural stress coefficients exceed baseline limits by 14.8% on central support pillars.";
      recommendations = [
        "Enforce strict 20-ton limit checks on flyover entrance channels.",
        "Schedule preventative concrete fatigue diagnostics next quarter."
      ];
      simulatedTelemetry = [
        { type: "BRIDGE_STRESS_COEFF", lat: baseLat, lng: baseLng, value: 1.15 },
        { type: "VIBRATION_HZ", lat: baseLat + 0.002, lng: baseLng + 0.002, value: 45.0 }
      ];
      break;

    case "CONSTRUCTION":
      scenarioPrediction = "Construction activity is projected to trigger severe noise and particulate air pollution warnings.";
      impactAnalysis = "PM2.5 indicators are modeled to reach 185 AQI, and local noise levels will exceed 85 dBA during day shifts.";
      recommendations = [
        "Deploy water mist suppression trucks across excavation grids.",
        "Restrict heavy machinery operation intervals to between 10:00 AM and 4:00 PM."
      ];
      simulatedTelemetry = [
        { type: "PARTICULATE_PM25", lat: baseLat, lng: baseLng, value: 185.0 },
        { type: "NOISE_LEVEL_DBA", lat: baseLat - 0.003, lng: baseLng + 0.006, value: 87.5 }
      ];
      break;

    default:
      scenarioPrediction = "Baseline city scenario model calculations executed.";
      impactAnalysis = "No major parameter variations detected across city registers.";
      recommendations = ["Continue standard telemetry monitoring cycles."];
      simulatedTelemetry = [];
      break;
  }

  const resultState: SimulationState = {
    id: simId,
    type: type.toUpperCase(),
    status: "COMPLETED",
    params,
    result: {
      scenarioPrediction,
      impactAnalysis,
      recommendations,
      simulatedTelemetry
    }
  };

  activeSimulations[simId] = resultState;
  return resultState;
}

// HTTP Server for Command Center REST metrics and Simulation control APIs
const server = http.createServer((req, res) => {
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "*");

  if (req.method === "OPTIONS") {
    res.writeHead(200);
    res.end();
    return;
  }

  if (req.url === "/health" || req.url === "/healthz" || req.url === "/health/liveness" || req.url === "/health/readiness") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ status: "healthy", service: "digital-twin-service" }));
    return;
  }

  if (req.url === "/command-center/metrics") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({
      weather: {
        temperatureCelsius: 28.5,
        humidityPercent: 62.0,
        condition: "Partly Cloudy"
      },
      traffic: {
        averageSpeedKph: 36.4,
        activeBottlenecks: 3
      },
      utilities: {
        reservoirCapacityPercent: 82.5,
        powerGridStatus: "STABLE"
      },
      cctv: {
        totalStreams: 142,
        onlineStreams: 138
      },
      activeIncidentsCount: 4
    }));
    return;
  }

  if (req.url === "/twin/simulations" && req.method === "POST") {
    let body = "";
    req.on("data", chunk => {
      body += chunk.toString();
    });
    req.on("end", () => {
      try {
        const payload = JSON.parse(body);
        if (!payload.type) {
          res.writeHead(400, { "Content-Type": "application/json" });
          res.end(JSON.stringify({ error: "Missing type parameter" }));
          return;
        }
        
        const simResult = runSimulationEngine(payload.type, payload.params || {});
        
        // Broadcast simulation trigger over WebSocket
        activeSubscriptions.forEach((client) => {
          if (client.ws.readyState === WebSocket.OPEN) {
            client.ws.send(JSON.stringify({
              event: "simulation_triggered",
              data: simResult
            }));
          }
        });

        res.writeHead(201, { "Content-Type": "application/json" });
        res.end(JSON.stringify(simResult));
      } catch (err) {
        res.writeHead(400, { "Content-Type": "application/json" });
        res.end(JSON.stringify({ error: "Invalid JSON body" }));
      }
    });
    return;
  }

  if (req.url === "/twin/simulations/status" && req.method === "GET") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify(Object.values(activeSimulations)));
    return;
  }

  res.writeHead(404);
  res.end();
});

// Set up WebSocket Server bound to the same port HTTP server
const wss = new WebSocketServer({ server });

interface ClientSubscription {
  ws: WebSocket;
  boundingBox?: {
    minLng: number;
    minLat: number;
    maxLng: number;
    maxLat: number;
  };
}

const activeSubscriptions: Set<ClientSubscription> = new Set();

// Check if telemetry coordinates intersect client's bounding-box
function isCoordinateInside(lat: number, lng: number, box?: ClientSubscription["boundingBox"]): boolean {
  if (!box) return true;
  return lng >= box.minLng && lng <= box.maxLng && lat >= box.minLat && lat <= box.maxLat;
}

wss.on("connection", (ws) => {
  logger.info("New browser client connected to Digital Twin Command Center");
  const sub: ClientSubscription = { ws };
  activeSubscriptions.add(sub);

  ws.on("message", (message) => {
    try {
      const payload = JSON.parse(message.toString());
      if (payload.action === "subscribe_bounds") {
        sub.boundingBox = payload.bounds;
        logger.info("Client updated 3D viewport bounding-box filter", payload.bounds);
      }
      if (payload.action === "toggle_cctv") {
        ws.send(JSON.stringify({
          event: "cctv_status",
          streamId: payload.streamId,
          status: "ONLINE",
          feedUrl: `rtsp://camera-command-center/${payload.streamId}`
        }));
      }
      if (payload.action === "trigger_simulation") {
        const simResult = runSimulationEngine(payload.type, payload.params || {});
        ws.send(JSON.stringify({
          event: "simulation_completed",
          data: simResult
        }));
      }
    } catch (_e) {
      logger.error("Failed to parse incoming WebSocket message");
    }
  });

  ws.on("close", () => {
    logger.info("Client disconnected from Digital Twin Command Center");
    activeSubscriptions.delete(sub);
  });
});

// Broadcast helper
function broadcastTelemetry(telemetryData: { sensorId: string; type: string; lat: number; lng: number; value: number }) {
  const messageStr = JSON.stringify({
    event: "telemetry_update",
    data: telemetryData,
  });

  activeSubscriptions.forEach((client) => {
    if (client.ws.readyState === WebSocket.OPEN) {
      if (isCoordinateInside(telemetryData.lat, telemetryData.lng, client.boundingBox)) {
        client.ws.send(messageStr);
      }
    }
  });
}

// Start Redis Subscriber & Mock Kafka loop
async function startEventLoop() {
  const redisSub = createClient({ url: REDIS_URL });
  
  try {
    await redisSub.connect();
    logger.info("Redis subscriber client linked successfully");

    await redisSub.subscribe("twin:alarms", (message) => {
      logger.warn(`Emergency alarm received: ${message}`);
      activeSubscriptions.forEach((client) => {
        if (client.ws.readyState === WebSocket.OPEN) {
          client.ws.send(JSON.stringify({ event: "alarm", message }));
        }
      });
    });
  } catch (err) {
    logger.warn("Redis is unavailable; proceeding with simulated local message buses.");
  }

  // Mock telemetry loop (every 3 seconds send simulated public vehicle or sensor moves)
  setInterval(() => {
    const lat = 12.9176 + (Math.random() - 0.5) * 0.02;
    const lng = 77.6244 + (Math.random() - 0.5) * 0.02;
    
    broadcastTelemetry({
      sensorId: "sensor-aqi-silkboard",
      type: "AIR_QUALITY",
      lat,
      lng,
      value: Math.floor(120 + Math.random() * 50),
    });
  }, 3000);
}

server.listen(PORT, () => {
  logger.info(`WebSocket and HTTP server is running on port ${PORT}`);
});

startEventLoop().catch((err) => {
  logger.error("Failed to start Digital Twin Engine event loops", err);
});
