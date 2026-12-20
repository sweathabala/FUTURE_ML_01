# Sales and Demand Forecasting Using Machine Learning

## Project Report

**Internship:** Future Interns – Machine Learning  
**Task:** FUTURE_ML_01 – Sales and Demand Forecasting  
**Domain:** Retail Analytics

## 1. Abstract

This project focuses on forecasting retail sales using historical business data and machine learning techniques. The workflow includes data cleaning, exploratory data analysis, feature engineering, model development, and evaluation.

Three forecasting approaches were compared: Seasonal Naive, LightGBM, and XGBoost. XGBoost achieved the best validation performance and was selected for generating future sales predictions. An interactive Streamlit dashboard was also developed to explore the forecast results.

## 2. Problem Statement

Retail businesses need to estimate future product demand to manage inventory and plan replenishment effectively.

The objective is to build a machine learning model that predicts sales across multiple stores and product families using historical sales patterns and supporting business information.

## 3. Dataset

Dataset: [Kaggle – Store Sales: Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)

The dataset includes historical sales, store information, oil prices, holidays, promotions, and transaction records.

- Training records: 3,000,888
- Stores: 54
- Product families: 33
- Training period: January 2013 – August 2017
- Test period: August 16–31, 2017

## 4. Methodology

### 4.1 Data Preparation
- Checked missing values, duplicates, and data consistency.
- Analysed supporting datasets.
- Integrated store, oil price, and holiday information.
- Prepared reusable training and testing datasets.

### 4.2 Exploratory Data Analysis
- Analysed daily, monthly, and seasonal sales trends.
- Compared store-wise and product family-wise sales.
- Examined promotion and holiday patterns.
- Identified major contributors to historical sales.

### 4.3 Feature Engineering
Created 32 additional features, including:
- Date and cyclical calendar features.
- Sales lags: 1, 7, 14, and 28 days.
- Rolling means and standard deviations.
- Store and product family categories.
- Promotion and oil price features.

Historical features were calculated without using future actual sales.

### 4.4 Model Development
Three approaches were evaluated:
1. Seasonal Naive Forecasting (7-day baseline).
2. LightGBM.
3. XGBoost.

A chronological 16-day validation period was used to compare model performance. Recursive forecasting was applied for multi-day predictions.

## 5. Model Evaluation

The models were evaluated using MAE, RMSE, and WAPE.

| Model | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| Seasonal Naive | 96.54 | 348.38 | 20.67% |
| LightGBM | 91.64 | 297.01 | 19.62% |
| XGBoost | 75.25 | 251.97 | 16.11% |

XGBoost achieved the lowest error across all three metrics and was selected as the final model. Validation also indicated an aggregate overforecast bias of approximately 7.08%.

## 6. Future Sales Forecast

The selected model generated predictions for the 16-day competition test period.

| Metric | Result |
|---|---:|
| Forecast records | 28,512 |
| Stores | 54 |
| Product families | 33 |
| Forecast duration | 16 days |
| Total predicted sales | 12,777,849.43 |

The final prediction CSV was validated for missing values, non-negative predictions, and correct Kaggle ID ordering.

## 7. Business Insights

The top three product families in the forecast were:

| Product Family | Contribution |
|---|---:|
| Grocery I | 28.84% |
| Beverages | 22.26% |
| Produce | 15.83% |

Together, these categories contribute approximately 66.93% of predicted sales.

Store-wise and store-family forecasts provide additional information for demand analysis and inventory planning.

## 8. Visualizations and Dashboard

Five visualizations were developed:
- Daily sales forecast.
- Top 10 stores.
- Top 10 product families.
- Product family contribution.
- Store-family heatmap.

A Streamlit dashboard was created with date, store, and product family filters, summary metrics, charts, detailed forecast records, and CSV download functionality.

## 9. Technologies Used

Python, Pandas, NumPy, Matplotlib, Scikit-learn, LightGBM, XGBoost, Streamlit, Jupyter Notebook, VS Code, Git, and GitHub.

## 10. Limitations

- Forecasts cover only the available 16-day test period.
- Predicted sales are estimates, not actual future sales.
- The selected model shows some aggregate prediction bias.
- Holiday features are aggregated by date rather than mapped precisely to individual store locations.
- Transaction data was excluded from the initial model due to incomplete historical coverage and unavailable future values.

## 11. Conclusion

This project demonstrates an end-to-end retail sales forecasting workflow, from data preparation and feature engineering to model evaluation and future prediction.

XGBoost achieved the best validation performance among the evaluated models. The resulting forecasts, business insights, and interactive dashboard demonstrate how machine learning can support retail demand analysis and inventory planning.

## 12. References

- [Kaggle – Store Sales Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [LightGBM Documentation](https://lightgbm.readthedocs.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)