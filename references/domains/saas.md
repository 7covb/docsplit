# SaaS checklist

- **Accounts and tenancy:** organizations/workspaces, data isolation between tenants, invite teammates, roles (owner/admin/member), transfer ownership
- **Auth:** SSO/SAML for business plans, MFA, session management, password reset
- **Onboarding:** signup → first value in minutes, sample data, guided setup, empty states
- **Billing:** plans and limits, free trial, upgrade/downgrade with proration, usage metering if usage-based, invoices with tax data, failed-payment dunning, cancellation flow
- **Plan enforcement:** feature flags/entitlements per plan, clear messaging at limits
- **Notifications:** transactional emails, in-app notifications, user preferences
- **Admin / internal tools:** support impersonation (audited), account lookup, manual plan changes
- **Integrations:** public API with keys and rate limits, webhooks, common integrations (Slack, Google, Zapier)
- **Data:** export (CSV/JSON), account and data deletion, backups, retention policy
- **Security and compliance:** audit log, encryption, DPA for B2B customers, SOC 2 readiness if selling to companies, local privacy law
- **Reliability:** status page, uptime monitoring, error tracking, incident process
- **Analytics:** activation, retention, churn, MRR; product analytics events
- **Support:** in-app help, docs/knowledge base, contact
