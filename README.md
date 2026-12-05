# Who are our best customers, and who are we losing?
**Customer segmentation (RFM + K-Means) and cohort retention for an Indian online store**

Python · pandas · NumPy · Matplotlib · Seaborn · scikit-learn · Jupyter

**Open the notebook:** [`Customer_Segmentation_RFM.ipynb`](Customer_Segmentation_RFM.ipynb) (GitHub shows all the charts directly, nothing to install).

## Business question
A mid-size online store sends the same discount email to everyone. Can customers be split into groups that behave differently, which ones are about to leave, and where should marketing spend go?

## Data
~56,000 transaction lines, 3,000 customers, Dec 2025 – Nov 2026. **The data is simulated** (`generate_data.py`) because I had no real company export. I built in realistic mess so the cleaning is real: mixed date formats, duplicates, returns, guest checkouts, city typos, zero prices, impossible quantities.

## What I did
1. **Cleaned** the raw file and logged every decision (duplicates, two date formats, returns, bad rows).
2. **Explored** sales by month, category, city and channel.
3. **RFM scoring** (recency, frequency, monetary) into 6 segments.
4. **K-Means** (elbow + silhouette) as a cross-check on the rules.
5. **Cohort retention** heatmap by first-purchase month.

## Key findings
| Finding | Number |
|---|---|
| Champions' share of customers vs revenue | 22% vs 56% |
| Top 20% of customers' share of revenue | 63% |
| At-Risk customers (stopped ~200 days ago) | 640 customers, ₹201 lakh past spend |
| Retention after month 1 / 3 / 6 | 65% / 53% / 35% |
| Hibernating customers' share of revenue | 3% |

K-Means agreed with RFM on Champions and Hibernating, but merged At-Risk with healthy Loyal customers, so I used the RFM rules for action.

![Segments](figures/02_rfm_segments.png)
![Cohorts](figures/05_cohort_retention.png)

## Recommendations
Win-back campaign for At-Risk customers · protect Champions without blanket discounts · nudge new customers to a second order · stop spending on Hibernating · plan around festive weeks.

## Limitations
Simulated data (numbers are illustrative); revenue not profit; segment thresholds are my judgement; one year only.

## Run it yourself
```
pip install -r requirements.txt
python generate_data.py
jupyter notebook Customer_Segmentation_RFM.ipynb
```

## Files
`Customer_Segmentation_RFM.ipynb` main analysis · `generate_data.py` builds the raw data · `data/` raw CSV · `figures/` charts · `outputs/rfm_segments.csv` customer list with segments
