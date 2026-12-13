# Tool roles

Check the current client's available tools, account and permissions. These services are examples. A category name in a workflow means any authorized provider for that role. Use user-provided files if no suitable tool is available. Never enable a connector or expand access implicitly.

| Category | Placeholder | Examples | Other options |
|----------|-------------|-----------------|---------------|
| Data warehouse | `data warehouse` | Snowflake, Databricks, BigQuery | Redshift, PostgreSQL |
| Email | `email` | Microsoft 365 | — |
| Office suite | `office suite` | Microsoft 365 | — |
| Chat | `chat` | Slack | Microsoft Teams |
| ERP / Accounting | `erp` | — (no supported MCP servers yet) | NetSuite, SAP, QuickBooks, Xero |
| Analytics / BI | `analytics` | — (no supported MCP servers yet) | Tableau, Looker, Power BI |

<!-- Adapted from upstream for independent tool discovery. -->
