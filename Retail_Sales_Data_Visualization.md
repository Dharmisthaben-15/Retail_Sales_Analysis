# Retail Sales Data Visualization

## Objective
Summarize the retail sales dataset and recommend visualizations that reveal store performance, seasonal trends, holiday impact, and feature relationships.

## Data Sources
- `Dataset/Raw/sales_data-set.csv`
  - Columns: `Store`, `Dept`, `Date`, `Weekly_Sales`, `IsHoliday`
  - Primary retail sales time series for each store and department.

- `Dataset/Raw/stores_data-set.csv`
  - Columns: `Store`, `Type`, `Size`
  - Store metadata for comparing sales by store type and size.

- `Dataset/Raw/Features_data_set.csv`
  - Columns: `Store`, `Date`, `Temperature`, `Fuel_Price`, `MarkDown1`–`MarkDown5`, `CPI`, `Unemployment`, `IsHoliday`
  - External features and economic indicators to explore correlations with sales.

## Key Visualization Goals
1. Revenue trends over time
2. Store and department performance
3. Holiday sales impact
4. External feature relationships
5. Store-type and size comparisons

## Recommended Charts

### 1. Weekly Sales Trend
- Line chart of total `Weekly_Sales` by `Date`
- Highlight holiday weeks using `IsHoliday`
- Use rolling average to smooth seasonality

Example insight:
- Identify peak sales months and observe whether holiday weeks produce clear spikes.

### 2. Sales by Store Type
- Bar chart or box plot of average `Weekly_Sales` grouped by `Type` from `stores_data-set.csv`
- Compare store type `A` vs `B`

Example insight:
- See whether type `A` stores have higher median sales than type `B` stores.

### 3. Top Stores and Departments
- Top 10 stores by cumulative `Weekly_Sales`
- Top departments by average sales
- Heatmap of sales by `Store` vs `Dept`

Example insight:
- Highlight highest-performing departments and the stores that contribute most of revenue.

### 4. Holiday vs Non-Holiday Sales
- Side-by-side box plots of `Weekly_Sales` for `IsHoliday == TRUE` and `FALSE`
- Weekly sales trend annotated with holiday dates

Example insight:
- Determine whether holiday weeks generate significantly larger sales and how large the seasonal jump is.

### 5. External Feature Correlation
- Scatter plots or pair plots for `Weekly_Sales` vs `Temperature`, `Fuel_Price`, `CPI`, `Unemployment`
- Use the merged dataset by `Store` and `Date`

Example insight:
- Check whether cooler or warmer temperatures align with higher sales and whether macro indicators move with revenue.

### 6. Markdown Promotion Effects
- Visualize markdown columns (`MarkDown1`–`MarkDown5`) over time
- Compare average sales on weeks with markdown activity vs weeks without

Example insight:
- Detect whether price/promotions correspond to temporary uplift in sales.

## Suggested Dashboard Sections
- `Sales Overview`: total weekly sales, trend line, holiday markers
- `Store Comparison`: sales by store type, store size distribution, best/worst stores
- `Department Analysis`: department sales ranking, department seasonal patterns
- `External Factors`: temperature, fuel price, CPI/unemployment impact
- `Holiday Performance`: holiday week sales vs baseline

## Example Python Workflow
```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sales = pd.read_csv('Dataset/Raw/sales_data-set.csv', parse_dates=['Date'])
stores = pd.read_csv('Dataset/Raw/stores_data-set.csv')
features = pd.read_csv('Dataset/Raw/Features_data_set.csv', parse_dates=['Date'])

merged = sales.merge(stores, on='Store', how='left')
merged = merged.merge(features.drop(columns=['IsHoliday']), on=['Store', 'Date'], how='left')

weekly = merged.groupby('Date', as_index=False')['Weekly_Sales'].sum()
plt.figure(figsize=(12, 5))
plt.plot(weekly['Date'], weekly['Weekly_Sales'], label='Total Weekly Sales')
plt.title('Total Weekly Retail Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Weekly Sales')
plt.legend()
plt.show()
```

## Practical Findings to Highlight
- Seasonal sales cycles and the strongest revenue periods.
- Holiday periods as sales drivers.
- Differences between store types and the effect of store size.
- Which departments contribute most to sales growth.
- Whether economic features like CPI and unemployment correlate with sales.

## Next Steps
1. Build the visualizations in the notebook or a dashboard.
2. Add summary text for each chart describing the pattern and business implication.
3. Use aggregated metrics (`sum`, `mean`, `median`) for stable comparisons.
4. Explore advanced analysis: `store` x `dept` sales matrix, holiday lag effects, or predictive seasonal models.
