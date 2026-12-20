# Sales and Demand Forecasting

A machine learning project that analyses historical retail sales and predicts future demand across multiple stores and product families.

## Project Overview

This project uses the Kaggle Store Sales – Time Series Forecasting dataset to understand sales patterns, develop forecasting models, and generate future sales predictions.

The workflow covers data preparation, exploratory data analysis, feature engineering, model evaluation, and business visualization.

## Objectives

- Analyse historical sales trends and seasonality.
- Prepare and clean retail datasets.
- Engineer time-based and historical sales features.
- Develop and compare forecasting models.
- Generate future sales predictions.
- Present business insights through an interactive dashboard.

## Dataset

[Kaggle – Store Sales: Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)

- Training records: 3,000,888
- Stores: 54
- Product families: 33
- Training period: January 2013 – August 2017
- Test period: August 16–31, 2017

Supporting datasets include store information, oil prices, holidays, and transactions.

## Workflow

1. **Data Preparation:** Cleaned and integrated sales and supporting datasets.
2. **EDA:** Analysed sales trends, seasonality, stores, product families, and promotions.
3. **Feature Engineering:** Created 32 additional features, including date, lag, rolling, promotion, and oil price features.
4. **Model Development:** Compared Seasonal Naive, LightGBM, and XGBoost.
5. **Evaluation:** Used chronological validation with MAE, RMSE, and WAPE.
6. **Forecasting:** Generated recursive predictions for the 16-day test period.
7. **Business Analysis:** Examined daily, store-wise, and product family-wise forecasts.

## Model Performance

| Model | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| Seasonal Naive | 96.54 | 348.38 | 20.67% |
| LightGBM | 91.64 | 297.01 | 19.62% |
| XGBoost | 75.25 | 251.97 | 16.11% |

**Final Model: XGBoost**

XGBoost achieved the lowest error across all three validation metrics. An aggregate overforecast bias of approximately 7.08% was also observed.

## Forecast Results

| Metric | Result |
|---|---:|
| Forecast records | 28,512 |
| Forecast duration | 16 days |
| Total predicted sales | 12,777,849.43 |

Grocery I, Beverages, and Produce together contribute approximately 66.93% of predicted sales.

## Visualizations

The project includes:
- Daily sales forecast.
- Top 10 stores.
- Top 10 product families.
- Product family contribution.
- Store-family heatmap.

## Interactive Dashboard

A Streamlit dashboard allows users to:
- Select forecast dates.
- Filter stores and product families.
- View forecast metrics and charts.
- Explore detailed predictions.
- Download filtered forecast data.

### Run the Dashboard

Install dependencies:

```bash
pip install pandas numpy matplotlib streamlit xgboost lightgbm scikit-learn
```

Run from the project root:

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Technologies

Python | Pandas | NumPy | Matplotlib | Scikit-learn | LightGBM | XGBoost | Streamlit | Jupyter Notebook | Git

## Limitations

- Predictions cover only the available 16-day test period.
- Forecasts are estimates, not actual sales.
- Some aggregate prediction bias remains.
- Holiday features are date-level aggregates rather than exact store-local indicators.

## Conclusion

This project demonstrates an end-to-end machine learning workflow for retail sales forecasting. It combines historical data analysis, feature engineering, model comparison, future predictions, and an interactive dashboard to support demand analysis and inventory planning.