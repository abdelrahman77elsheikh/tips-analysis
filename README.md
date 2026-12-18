# Restaurant Tips Analysis

A small data-analysis project on the **tips dataset** (244 restaurant bills).

## Files
| File | Description |
|------|-------------|
| `tips.csv` | The dataset (source: seaborn-data) |
| `analysis.py` | Python script that prints tip statistics |

## Columns
`total_bill`, `tip`, `sex`, `smoker`, `day`, `time`, `size`

## How to run
```bash
pip install pandas
python analysis.py
```

## Key findings
- Total bills: **$4,827.77**, total tips: **$731.58**
- Overall tip rate: **15.2%**, average tip: **$3.00**
- Saturday had the highest tips (**$260.40**), then Sunday (**$247.39**); Friday had the lowest (**$51.96**)
- Dinner brought **$546.07** in tips vs **$185.51** for lunch

## Visualization
An interactive dashboard was built in **Power BI** using the same dataset
(`tips_dashboard.pbix`).
