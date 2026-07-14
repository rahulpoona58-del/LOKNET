FROM node:20-alpine AS base
RUN apk add --no-cache libc6-compat
WORKDIR /app
RUN npm install -g pnpm

FROM base AS builder
COPY . .
RUN pnpm install --frozen-lockfile
RUN pnpm run build --filter=developer-portal

FROM base AS runner
WORKDIR /app
ENV NODE_ENV=production
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs
COPY --from=builder /app/apps/developer-portal/public ./apps/developer-portal/public
COPY --from=builder --chown=nextjs:nodejs /app/apps/developer-portal/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/apps/developer-portal/.next/static ./apps/developer-portal/.next/static
USER nextjs
EXPOSE 3002
ENV PORT=3002
CMD ["node", "server.js"]
