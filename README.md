# Retail Sales Analysis
 This project performs an end-to-end retail sales analysis using weekly sales data and supporting store and feature datasets. The workflow includes data loading, cleaning, merging, missing-value handling, exploratory analysis, and visualization to uncover trends in store performance, seasonal behavior, and external factors affecting sales.

![CI logo](https://codeinstitute.s3.amazonaws.com/fullstack/ci_logo_small.png)

## Dataset Content
- Dataset name: cleaned_retail_sales.csv
- Rows: 421,570
- Columns: 16
- Store: store identifier
- Dept: department identifier
- Date: weekly date
- Weekly_Sales: sales amount for that week
- IsHoliday: whether the week is a holiday week
- Temperature: average temperature for the week
- Fuel_Price: fuel price for the week
- MarkDown1–MarkDown5: markdown promotional discount variables
- CPI: consumer price index
- Unemployment: unemployment rate
- Type: store type
- Size: store size

## Business Requirements

1) Understand overall sales performance across stores and departments.
2) Identify which stores and departments contribute the highest weekly sales.
3) Analyze the effect of holidays and promotional periods on sales.
4) Explore how external factors such as temperature, fuel price, CPI, and unemployment relate to sales behavior.
5) Produce clear visual insights to support business decision-making for planning and performance review.


## Hypothesis and how to validate?

- Hypothesis 1: Higher markdowns may increase sales during promotional periods.

  Validation: Group the data by markdown level and compare average weekly sales before and after promotions.
- Hypothesis 2: Holiday weeks lead to higher sales than non-holiday weeks.

  Validation: Compare average weekly sales for holiday and non-holiday periods using summary statistics and charts.
- Hypothesis 3: External factors such as temperature, fuel price, CPI, and unemployment influence sales behavior.

  Validation: Analyze correlations and visualize relationships between these variables and weekly sales.
## Project Plan

- Load the retail sales data into a Jupyter Notebook using pandas.
- Clean and preprocess the data by:
- parsing the date column
- handling missing values
- standardizing column values where needed
- creating derived features if required
- Perform exploratory data analysis to examine:
- sales trends over time
- store and department performance
- holiday effects on sales
- relationships between sales and external factors such as temperature, fuel price, CPI, and unemployment
- Create visualizations such as:
- bar charts for store and department comparisons
- line charts for sales trends over time
- charts comparing holiday and non-holiday sales
correlation plots for external factors
- Summarize findings and present insights for business decision-making


## The rationale to map the business requirements to the Data Visualisations

- Requirement 1: Understand overall sales performance across stores and departments

Rationale: bar charts and line charts make store and department performance easy to compare.
- Requirement 2: Identify high-performing stores and departments

Rationale: ranked bar charts clearly highlight the strongest contributors to weekly sales.
- Requirement 3: Analyze the effect of holidays and promotions

Rationale: comparison charts such as bar plots and boxplots help show differences between holiday and non-holiday periods.
- Requirement 4: Explore the relationship between external factors and sales

Rationale: scatter plots and correlation heatmaps help visualize how temperature, fuel price, CPI, and unemployment relate to weekly sales.
## Analysis techniques used

Pandas for data loading, cleaning, grouping, and aggregation
Date feature engineering to derive time-based attributes such as month and quarter
Descriptive statistics to summarize sales and related variables
Correlation analysis to examine relationships between sales and external factors
Data visualization using Matplotlib and Seaborn to communicate insights clearly
Limitations:
- Historical dataset only; no forecasting or predictive modeling
- No customer-level personal data available
- External market and competitor data not included

Alternative approaches:
- use ARIMA or Prophet for demand forecasting if more time-series data exists
- build a classification model for high-value product recommendations if customer features are available

Generative AI usage:
- GitHub Copilot helped draft analysis snippets and documentation structure
- AI supported review of plotting code and README formatting

## Ethical considerations

The dataset is aggregated and contains no personally identifiable information.
The analysis is limited to sales performance and does not involve individual customer profiling.
Recommendations should be validated by stakeholders before any operational implementation.

## Unfixed Bugs

- No major functional bugs were identified in the analysis workflow.
- A known limitation is that no interactive dashboard was built within the current scope.
- Forecasting and demand prediction were not implemented in this version.
- The project also improved handling of date-time features and the use of Seaborn for advanced visualizations.

## Development Roadmap

Challenges

- Cleaning inconsistent markdown and promotional data
- Standardizing store and department-related values
- Handling missing values in external feature columns

Strategies Used

- Standardized text values using .str.lower().str.strip()
- Applied pd.to_datetime for date parsing
- Filled missing markdown values with 0 and imputed CPI/unemployment using column  means

Next Learning Goals

- Add forecasting with Prophet or ARIMA
- Build an interactive dashboard with Streamlit or Dash
- Extend the analysis to include more advanced promotion and seasonality insights

## Main Data Analysis Libraries
- pandas — data loading, cleaning, grouping, and pivoting
- numpy — numeric calculations and derived features
- matplotlib — base charting
- seaborn — statistical visualizations
- plotly — interactive charts
- streamlit — simple dashboard-style presentation



## Credits
LMS
Copilot

### Content
Retail sales analysis approach informed by the project brief and the provided retail sales datasets.
Visualization techniques based on examples from pandas, seaborn, and matplotlib documentation.
Project structure and documentation supported by GitHub Copilot and the Code Institute learning materials.

## Acknowledgements

- Thanks to Code Institute for the project brief and assessment framework.
- Thanks to peers and mentors who reviewed the analysis and documentation.