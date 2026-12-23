---
name: ecommerce-tracking
description: Plan, write and check GA4 ecommerce tracking for an online store, covering the event sequence from product view to purchase and refund, the items array, the data layer pushes, one definition of revenue, repeat purchase protection and a script that validates a purchase payload. Use when asked to set up ecommerce tracking or enhanced ecommerce in GA4, track purchases, add to cart or checkout steps, write the purchase dataLayer push, fix missing or doubled revenue in GA4, track refunds, or set up store tracking on Shopify, WooCommerce or a custom shop.
metadata:
  version: 1.0.0
---

# Ecommerce tracking

Store tracking has one job. The orders and revenue in analytics should match the store closely enough to steer by. This skill sets the events, the exact payloads and the checks that keep a purchase from being lost or counted twice.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The platform and who controls the checkout. Hosted checkout, plugin or custom code.
2. How people pay. Card on site, or a redirect to a payment provider and back.
3. What revenue means here. With tax or without, with shipping or without, before discounts or after.
4. What is tracked today and how far GA4 is from the store's own order count.

## The method
1. **Write the revenue definition** in one sentence and use it for GA4 and every ad platform.
2. **Pick the events** from the table. Launch with the must have rows. Add the rest after the purchase numbers reconcile.
3. **Write each data layer push** with real field names and types, using the same product ids as the product feed.
4. **Fire `purchase` from the confirmed order**, once, with the store's own order number as `transaction_id`.
5. **Protect against repeats.** The confirmation page must not send the purchase again on reload, on back or from an email link.
6. **Handle the payment redirect.** List the payment provider as an unwanted referral, and make sure people who never return to the site are still counted, from the server if needed.
7. **Validate the payload** with the script, even when it looks right, then place a real test order and follow it into GA4.
8. **Reconcile a week** of orders with `data-reconciliation` before anyone reports revenue from GA4.

## The events
| Event | Fires when | Must carry | Phase |
|---|---|---|---|
| `view_item` | A product page is shown | `currency`, `value`, `items` | Launch |
| `add_to_cart` | An item is added | `currency`, `value`, `items` | Launch |
| `begin_checkout` | Checkout starts | `currency`, `value`, `items` | Launch |
| `purchase` | The order is confirmed | `transaction_id`, `currency`, `value`, `items` | Launch |
| `view_item_list` and `select_item` | A list is shown, a product is picked from it | `item_list_name`, `items` | Next |
| `view_cart` and `remove_from_cart` | The cart is opened, an item is removed | `currency`, `value`, `items` | Next |
| `add_shipping_info` and `add_payment_info` | Those checkout steps are completed | `shipping_tier` or `payment_type` | Next |
| `refund` | An order is refunded | `transaction_id`, and `items` for a part refund | Next |

Each item needs `item_id` or `item_name`. Send both, plus `price`, `quantity`, `item_brand` and `item_category` where known.

## The purchase push
```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({ ecommerce: null });   // clear the previous ecommerce object
window.dataLayer.push({
  event: "purchase",
  ecommerce: {
    transaction_id: "10482",
    value: 129.90,
    currency: "USD",
    tax: 10.40,
    shipping: 5.00,
    coupon: "WELCOME10",
    items: [
      { item_id: "SKU-204", item_name: "Oak side table", item_brand: "Northwood", item_category: "Tables", price: 89.95, quantity: 1 },
      { item_id: "SKU-311", item_name: "Table lamp", item_brand: "Northwood", item_category: "Lighting", price: 39.95, quantity: 1 }
    ]
  }
});
```

Google's reference sets `value` to the items total and sends `tax` and `shipping` beside it. Whatever you choose, choose once.

## The payload checker
Save the pushed object as JSON and run this from the skill's folder. Two samples are in `assets`.

```
$ python scripts/check_purchase.py assets/sample-purchase-bad.json
Level  Finding
WARN   transaction_id is a number. Send it as text so leading zeros survive.
ERROR  currency is 'usd'. Use a three letter code in capitals, such as USD.
ERROR  value is '129.90'. Send a number, not text.
ERROR  Item 2 price is '39.95'. Send a number.

Items               2
Errors and warnings 3 and 1
Verdict             Fix the errors. This purchase would be lost or wrong in GA4.
```

Use `python3` where `python` is not found.

## Why GA4 and the store disagree
| Sign | Usual cause |
|---|---|
| GA4 has fewer orders | Visitors declined cookies, a blocker stopped the tag, or the buyer never came back from the payment page |
| GA4 has more orders | The confirmation page fires again on reload, or two tags send the purchase |
| Order counts match, revenue differs | Tax, shipping or discounts are in one number and not the other, or a currency is missing |
| Sales credited to the payment provider | The provider is not on the unwanted referrals list |
| Products show as `(not set)` | The `items` array is empty or the ids differ between events |

## Platform notes
- **Hosted checkouts** such as Shopify run tracking inside the platform's own pixel or app settings. An ordinary container does not see the checkout pages, so use the platform's route for checkout and purchase events.
- **Plugin stores** such as WooCommerce usually get the data layer from a plugin. Check that the plugin and hand made tags do not both send the same event.
- **Custom shops** should push from the server rendered confirmation, keyed to the order, so a reload renders no second push.

## Rules that matter
- Never read prices from the visible page text. Take numbers from the order data.
- A free order keeps `value` at 0. A missing value stays missing and is logged, never sent as 0.
- Use the same `item_id` in every event and in the product feed.
- Refunds made in the back office reach GA4 only if something sends them. Decide whether GA4 revenue is before refunds and say so on every report.
- GA4 will never match the store to the last order. The store is the record of revenue. GA4 explains where it came from.

## Output format
1. The brief in four lines and the revenue definition.
2. The event table for this store, launch and next.
3. The data layer push for each launch event as code.
4. The repeat protection and payment redirect plan.
5. The checker output for the purchase payload.
6. The test order script and what to see in GA4.
7. Open questions with a recommended answer for each.

## Related skills
`gtm-setup` (tags and triggers), `ga4-setup`, `conversion-tracking` (send purchases to ad platforms), `data-reconciliation` (compare with the store), `funnel-analysis` (read the checkout steps), `server-side-tracking`.

## Limits
Say which platform facts were checked on the live store and which were assumed. Platform checkout rules change, so confirm the current route in the platform's own settings. The checker validates one payload. It does not prove the event fires on every order.
