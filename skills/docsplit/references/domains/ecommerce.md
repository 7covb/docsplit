# E-commerce checklist

Baseline areas and flows for online stores. Research refines it for the specific project and region.

- **Catalog:** categories, variants (size/color) with their own stock and SKU, images, search with filters and sorting, out-of-stock handling, related products
- **Cart:** persistent cart (guest and logged-in, merged at login), quantity limits, price recalculated on the server, abandoned-cart recovery
- **Checkout:** guest checkout, minimal fields, address autocomplete, shipping options and cost before payment, order summary, coupons/discount codes, stock reserved during payment and released on timeout
- **Payments:** local methods for the region (cards, transfers, wallets), webhook as the source of truth for "paid", idempotency, failed/pending payments, refunds and partial refunds
- **Orders:** status lifecycle (pending → paid → preparing → shipped → delivered / cancelled / returned), confirmation and status emails, tracking number, order history for the customer
- **Returns and exchanges:** policy page, return request flow, stock reintegration, refund
- **Shipping and fulfillment:** zones and rates, carriers integration, store pickup, packing slip, digital goods delivery if any
- **Tax and invoicing:** prices with/without tax, electronic invoices or receipts required by local law (e.g. boleta/factura electrónica in Chile via SII)
- **Customer account:** addresses, order history, wishlist, account deletion
- **Back office:** product and stock management, bulk import, order management, refunds, customer lookup, basic sales reports
- **Trust and conversion:** reviews, clear shipping/return info, secure-payment signals, contact channel
- **Legal:** terms and conditions, privacy policy, consumer-protection rules (right of withdrawal/retracto), cookie consent
- **Marketing:** SEO for product pages, sitemap, structured data, analytics and conversion tracking, newsletter
- **Security:** never store card data (PCI scope on the provider), rate-limit login and checkout, fraud checks
- **Performance:** fast product and listing pages, image optimization, mobile-first (most traffic is mobile)
