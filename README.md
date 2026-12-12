# SmartCart: Customer Segmentation

Groups e-commerce customers by spending and buying behaviour, so each group can get different marketing.

## Data
`smartcart_customers.csv`: 2,240 customers, 22 columns (demographics, spending, purchase channels, campaign response).

## Method
1. Filled 24 missing incomes with the median
2. Created total spending and other features
3. Removed 4 outliers, leaving 2,236 customers
4. Scaled 8 behaviour features
5. Compared k = 2 to 6 using elbow and silhouette, then ran K-Means with k = 3

## Segments
| Segment | Customers | Avg. income | Avg. spending | Campaign response | Action |
|---|---|---|---|---|---|
| Budget browsers | 1,015 | 34,617 | 95 | 9% | Low-price bundles |
| Deal-driven shoppers | 531 | 54,772 | 697 | 15% | Timed discounts, loyalty points |
| Premium buyers | 690 | 75,284 | 1,287 | 24% | Early access, premium catalogue |

Campaign response was not used for clustering.

## Run it
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Limitations
- Silhouette score at k = 3 is about 0.32, so the segments overlap. k = 2 scores higher (0.36) but is less useful.
- The data is a single snapshot, and the suggested actions have not been tested.
