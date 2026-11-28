# Generic product checklist

Areas almost every product ends up needing. Use it for project types without a dedicated file, and keep only what applies.

- **Identity:** sign-up, login, password reset, email verification, social/SSO login, account deletion
- **Roles and permissions:** who can see and do what; admin vs regular users; audit of sensitive actions
- **Onboarding:** first-run experience, empty states, sample data
- **Core flow:** the one journey that delivers the product's value — map it end to end, including errors and cancellation
- **Notifications:** transactional emails, in-app, push; user preferences and unsubscribe
- **Payments (if any):** provider, receipts/invoices, refunds, failed payments, taxes
- **Admin / back office:** manage users, content and data without touching the database
- **Search and filters** when there is a catalog of anything
- **Data protection:** privacy policy, terms, consent, data export/deletion, local law (e.g. GDPR, Chile's Ley 21.719, LGPD)
- **Security:** rate limiting, input validation, secrets management, backups and restore test
- **Accessibility:** keyboard navigation, contrast, screen-reader labels (WCAG 2.2 AA)
- **Observability:** error tracking, logs, uptime monitoring, basic product analytics
- **Performance and SEO** for public pages
- **Internationalization:** language, currency, time zones, date formats
- **Support:** contact channel, FAQ, status page
- **Operations:** environments (dev/staging/prod), CI/CD, migrations, rollback, feature flags
