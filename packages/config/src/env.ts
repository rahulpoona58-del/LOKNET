import { z } from "zod";

export const EnvSchema = z.object({
  // Backend & APIs
  NEXT_PUBLIC_GATEWAY_URL: z.string().url().default("http://localhost:8000/graphql"),
  NEXT_PUBLIC_GATEWAY_WS: z.string().url().default("ws://localhost:8000/graphql"),
  
  // Security
  JWT_SECRET_KEY: z.string().min(12, "JWT secret key must be at least 12 characters long"),
  JWT_ALGORITHM: z.string().default("HS256"),
  ACCESS_TOKEN_EXPIRE_MINUTES: z.coerce.number().default(15),
  REFRESH_TOKEN_EXPIRE_DAYS: z.coerce.number().default(7),

  // OAuth Credentials
  GOOGLE_CLIENT_ID: z.string().optional(),
  GOOGLE_CLIENT_SECRET: z.string().optional(),
  GITHUB_CLIENT_ID: z.string().optional(),
  GITHUB_CLIENT_SECRET: z.string().optional(),

  // Databases
  DATABASE_URL: z.string().min(10, "PostgreSQL Database URL is required"),
  MONGODB_URI: z.string().min(10, "MongoDB URI is required"),
  REDIS_URL: z.string().url().default("redis://localhost:6379/0"),

  // Spatial Maps API
  NEXT_PUBLIC_MAPBOX_ACCESS_TOKEN: z.string().min(1, "Mapbox access token is required"),
  NEXT_PUBLIC_CESIUM_ION_TOKEN: z.string().optional(),

  // Streaming brokers
  KAFKA_BOOTSTRAP_SERVERS: z.string().default("localhost:9092"),
  MQTT_BROKER_URL: z.string().default("mqtt://localhost:1883"),

  // AI capabilities
  OPENAI_API_KEY: z.string().optional(),
  AI_SERVICE_URL: z.string().url().default("http://localhost:8008"),
});

export type Env = z.infer<typeof EnvSchema>;

export function validateEnv(env: Record<string, unknown>): Env {
  const result = EnvSchema.safeParse(env);
  if (!result.success) {
    console.error("❌ Invalid environment variables:", result.error.format());
    throw new Error("Invalid environment configuration.");
  }
  return result.data;
}
