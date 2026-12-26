# SmartCart: Customer Segmentation

Groups e-commerce customers by spending and buying behaviour, so each group can get different marketing instead of one campaign for everyone.

**Live demo:** https://smartcart-7jnjqq4ugu9xgskrr8s2mn.streamlit.app/

## Data

`smartcart_customers.csv` (included in this repo): 2,240 customers, 22 columns covering demographics, spending by product category, purchase channels and campaign response (`Response`).

## Method

1. Filled 24 missing incomes with the median.
2. Created total spending (sum of the six product-category spend columns) and other features.
3. Removed 4 outliers (age 90+ or income 600,000+), leaving 2,236 customers.
4. Scaled 8 behaviour features with `StandardScaler`: income, total spending, recency, deal purchases, web purchases, catalogue purchases, store purchases and web visits per month.
5. Compared k = 2 to 6 using elbow and silhouette analysis, then ran K-Means with k = 3 (`n_init=10`, `random_state=42`).

Campaign response (`Response`) was not used for clustering; it was held back to profile the segments afterwards.

## Segments

| Segment | Customers | Avg. income | Avg. spending | Campaign response | Action |
|---|---:|---:|---:|---:|---|
| Budget browsers | 1,015 | 34,617 | 95 | 9% | Low-price bundles, first-purchase offers |
| Deal-driven shoppers | 531 | 54,772 | 697 | 15% | Timed discounts, loyalty points |
| Premium buyers | 690 | 75,284 | 1,287 | 24% | Early access, premium catalogue |

Segment behaviour in brief: budget browsers spend little but visit the web store often; deal-driven shoppers make the most deal purchases; premium buyers spend the most, buy heavily in store and via catalogue, and visit the website least. Their campaign response (24%) is nearly three times the budget browsers' (9%), which is the case for targeting spend by segment.

## Tech stack

Python, Pandas, scikit-learn, Matplotlib, Seaborn, Streamlit

## Repository structure

```
smartcart.ipynb          # EDA, feature engineering, elbow/silhouette, K-Means, segment profiling
smartcart_customers.csv  # customer data (2,240 rows, 22 columns)
app.py                   # Streamlit app: assigns a customer profile to a segment
requirements.txt         # dependencies
```

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The full analysis is in `smartcart.ipynb`.

## Limitations and next steps

- The silhouette score at k = 3 is about 0.32, so the segments overlap. k = 2 scores higher (about 0.36) but only splits low and high spenders, which is less useful for marketing; k = 3 also separates out the deal-driven buyers.
- The data is a single snapshot: customers move between segments over time, and the suggested actions have not been tested.
- Next: track segment migration over time and test campaign uplift per segment.

## Author

Ritik Sain — [LinkedIn](https://www.linkedin.com/in/ritikrj23) · [GitHub](https://github.com/Ritiksain12)
