# Lab 4: Product pages for a flash sale

The lab brief gives targets, not solutions. The design is yours.

## Scenario

A small online shop is running its first flash sale tomorrow. Its product pages load fine on a normal day, but marketing expects traffic to jump about 20× during the sale. If pages slow down or fail, customers leave and the sale flops.

## What it must do

- Show a product page: name, description, price and stock level.
- Let staff update a product's price and stock.

## Targets

- Product pages: p99 under 100 ms at 400 requests per second, sustained for 2 minutes.
- Price and stock changes are visible on product pages within 10 seconds.
- Product pages keep being served if any one app container is killed during the load.
- 10,000 products in the catalog.

## Environment

Docker Compose on a laptop. Each container is capped at 0.5 CPU and 256 MB of memory. The database must be PostgreSQL.

## Deliverables

- Design doc
- The running system, in the lab repo
- Measured results against the targets

---

## Lab repo

{Link, added by create-lab}

## Spec changes

None.

## Grade

{Added by grade-lab}
