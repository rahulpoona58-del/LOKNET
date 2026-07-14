export class EnterpriseLogger {
  private context: string;

  constructor(context: string) {
    this.context = context.toUpperCase();
  }

  private logMessage(level: "INFO" | "WARN" | "ERROR" | "DEBUG", msg: string, ...meta: unknown[]) {
    const timestamp = new Date().toISOString();
    const formatted = `[${timestamp}] [${level}] [${this.context}]: ${msg}`;
    
    if (level === "ERROR") {
      console.error(formatted, ...meta);
    } else if (level === "WARN") {
      console.warn(formatted, ...meta);
    } else if (level === "DEBUG") {
      if (process.env.NODE_ENV !== "production") {
        console.debug(formatted, ...meta);
      }
    } else {
      console.log(formatted, ...meta);
    }
  }

  info(msg: string, ...meta: unknown[]) {
    this.logMessage("INFO", msg, ...meta);
  }

  warn(msg: string, ...meta: unknown[]) {
    this.logMessage("WARN", msg, ...meta);
  }

  error(msg: string, ...meta: unknown[]) {
    this.logMessage("ERROR", msg, ...meta);
  }

  debug(msg: string, ...meta: unknown[]) {
    this.logMessage("DEBUG", msg, ...meta);
  }
}

export const logger = new EnterpriseLogger("GLOBAL");
