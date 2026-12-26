# Executive Summary

## Objective
Segment retail customers using verified RFM behaviour and K-Means clustering to support differentiated retention and engagement decisions.

## Scope and verified results
The UCI Online Retail dataset covers **2010-12-01 to 2011-12-09**. After removing exact duplicates, cancellations, invalid positive-sales rows and missing CustomerID values from customer-level modelling, **4,338 customers** remained. Positive recorded revenue was **£8,887,208.89**.

The selected solution used **k=2**, selected after comparing k=2–7. Its silhouette score was **0.433** and Davies-Bouldin index was **0.892**.

## Main findings
- The customer base separates into 2 behaviourally distinct groups on log-transformed, standardised Recency, Frequency and Monetary features.
- **Recently Active Customers** has the highest median recorded spend; validate margin and repeatability before prioritising investment.
- **At-Risk / Inactive Customers** has the highest median recency and merits a re-engagement hypothesis, not an assumed churn diagnosis.
- Returns, cancellations and missing customer identifiers are material data-quality considerations and are reported separately from the positive-purchase RFM view.

## Decision focus
Use segment-level campaigns as testable hypotheses. Establish baselines, run controlled tests where possible, and monitor retention, repeat purchase, conversion, margin and opt-out KPIs.
