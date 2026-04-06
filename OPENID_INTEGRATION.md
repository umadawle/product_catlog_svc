# OpenID Connect Integration

This service supports JWT-based auth compatible with OpenID Connect providers.

## Configuration

Set the following in your `.env.*` file:

```
SECRET_KEY=<your-signing-key>
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Protecting Routes

Use FastAPI's `Depends` with `core/security.py` to verify tokens on any router.
