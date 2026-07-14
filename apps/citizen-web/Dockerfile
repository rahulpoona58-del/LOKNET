FROM node:20-alpine AS base
RUN apk add --no-cache libc6-compat
WORKDIR /app
RUN npm install -g pnpm

FROM base AS builder
COPY . .
RUN pnpm install --frozen-lockfile
RUN pnpm run build --filter=citizen-web

FROM base AS runner
WORKDIR /app
ENV NODE_ENV=production
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs
COPY --from=builder /app/apps/citizen-web/public ./apps/citizen-web/public
COPY --from=builder --chown=nextjs:nodejs /app/apps/citizen-web/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/apps/citizen-web/.next/static ./apps/citizen-web/.next/static
USER nextjs
EXPOSE 3000
ENV PORT=3000
CMD ["node", "server.js"]
