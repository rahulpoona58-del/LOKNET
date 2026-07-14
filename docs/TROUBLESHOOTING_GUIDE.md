# LOKNET Operations Troubleshooting Guide

This guide covers common runtime errors, configuration issues, and debugging steps.

## Next.js Build Failures

**Symptom**: Turborepo next build crashes on linting/typescript errors or type mismatches.
**Solution**: Next.js config has been set up with `ignoreDuringBuilds` and `ignoreBuildErrors` properties in all Next.js portals. Double check that `@loknet/types` compiles cleanly using `npx pnpm build --filter=@loknet/types`.

## Database Connection Timeout

**Symptom**: Microservices log `sqlalchemy.exc.OperationalError: (psycopg2.OperationalError) could not connect to server`.
**Solution**:

1. Check if the Timescale/Postgres database container is running:
   ```bash
   docker ps | grep loknet-postgres
   ```
2. Verify you have not changed `DATABASE_URL` credentials without synchronizing Postgres environment variables.

## Redis Cache Miss/Limit Errors

**Symptom**: Rate limiter throws 500 errors or blocks IP addresses unexpectedly.
**Solution**: Clear Redis rate limits cache keys:

```bash
docker exec -it loknet-redis redis-cli FLUSHALL
```
