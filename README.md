# CRM Integrations Service

Service layer for syncing Zoho CRM data with external CRM platforms.

## Supported Platforms
- Salesforce (in progress)
- HubSpot (planned)
- Pipedrive (planned)

## Architecture
```
┌──────────────┐     ┌──────────────┐     ┌──────────────────┐
│  Zoho CRM    │────▶│  Sync Engine │────▶│  External CRMs   │
│  Webhooks    │     │  (this svc)  │     │  SF / HS / PD    │
└──────────────┘     └──────┬───────┘     └──────────────────┘
                            │
                     ┌──────▼───────┐
                     │  Event Queue │
                     │  (Redis)     │
                     └──────────────┘
```

## Team
| Member | Area |
|--------|------|
| Alice  | Salesforce connector |
| Bob    | Rate limiting & resilience |
| Carol  | Webhook delivery |
| Evan   | Connection pooling |
