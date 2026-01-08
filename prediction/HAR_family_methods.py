#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar 28 15:14:33 2025

@author: macbook
"""

from statsmodels.tsa.arima.model import ARIMA
import statsmodels.api as sm
import datetime
import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
# Example usage
# Load your data

#data = pd.read_csv('/Users/macbook/Documents/PhD_Documents/sentiment_methods/total_data/Brent/sentiment_Brent.csv')
data = pd.read_csv('/Users/macbook/Documents/PhD_Documents/sentiment_methods/total_data/WTI//sentiment_WTI.csv')

data = data[data['Date'] < '2024-01-01']
Q1 = data['RV'].quantile(0.25)
Q3 = data['RV'].quantile(0.75)
IQR = Q3 - Q1
high_volatility_threshold = Q3 + 1.5 * IQR


# Filter the data to only keep rows with high volatility
#data = data[data['RV'] >= high_volatility_threshold]


# Rowlling window according to Patton 2011
def rolling_window_forecasting(data, window, horizon, rv_column, verbose):
    print(f'Running RW benchmark for horizon = {horizon}') if verbose else None
    data = data[rv_column].to_frame().copy()
    data['pred'] = data[rv_column].rolling(window=window).mean().shift(horizon)
    data = data.dropna()
    return data



# RiskMetrics according to Patton 2011
def risk_metrics(data, l, horizon, rv_column, verbose):
    print(f'Running RM benchmark for horizon = {horizon}') if verbose else None
    data = data[rv_column].to_frame().copy()
    index = data.index
    data.loc[index[0: horizon], 'pred'] = 0
    for i in range(horizon, len(data.index)):
        data.loc[index[i], 'pred'] = (l * data.loc[index[i-horizon], 'pred']) + ((1 - l) * data.loc[index[i-horizon], rv_column])
    data = data.dropna()
    return data


# ARIMA as a forecasting benchmark
def arima(data, order, train_win_size, horizon, rv_column, verbose):
    print(f'Running ARIMA benchmark for horizon = {horizon}') if verbose else None
    data = data[rv_column].to_frame().copy()
    all_test_preds = []
    for i, sample in enumerate(data.rolling(window=train_win_size + horizon)):
        if len(sample) == train_win_size + horizon:
            x = sample.iloc[:-horizon]
            y = sample.iloc[-1:]
            test_pred = y
            model = ARIMA(x, order=order).fit()
            pred = model.forecast(steps=horizon)
            #print(model.summary())
            test_pred.loc[y.index, 'pred'] = pred.values[-1]
            all_test_preds.append(test_pred)
    return pd.concat(all_test_preds, axis=0)


# Rolling window A1R with window = train_win_size
def ar1(data, train_win_size, horizon, rv_column, verbose):
    print(f'Running AR-1 benchmark for horizon = {horizon}') if verbose else None
    
    assert len(data) - horizon >= train_win_size
    
    data = data[rv_column].to_frame().copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def only_sentiment(data, train_win_size, horizon, rv_column, sentiment_column, verbose):
    print(f'Running AR-1 benchmark for horizon = {horizon}') if verbose else None
    
    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, sentiment_column]].copy()
    data['sentiment_d'] = data[sentiment_column].shift(horizon)
    
    data = data.drop([sentiment_column], axis=1)
    
    data = data.dropna()
    
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data

# Rolling window HAR with window = train_win_size
def har(data, train_win_size, horizon, rv_column, verbose):
    print(f'Running HAR benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[rv_column].to_frame().copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def har_sent(data, train_win_size, horizon, rv_column, sentiment_column, verbose):
    """
    HAR benchmark with sentiment integration.
    
    Parameters:
    - data: DataFrame containing the input features.
    - train_win_size: Size of the training window.
    - horizon: Forecast horizon.
    - rv_column: Column name for realized volatility (target variable).
    - sentiment_column: Column name for sentiment scores.
    - verbose: Whether to print verbose output.
    """
    print(f'Running HAR benchmark for horizon = {horizon}') if verbose else None

    # Check that data length allows for train_win_size and horizon
    assert len(data) - horizon >= train_win_size

    # Create a copy of relevant columns
    data = data[[rv_column, sentiment_column]].copy()

    # Lagged realized volatility and rolling averages
    data['rv_d'] = data[rv_column].shift(horizon)  # Daily lag
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)  # Weekly avg
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)  # Monthly avg

    # Lagged sentiment and rolling averages
    data['sentiment_d'] = data[sentiment_column].shift(horizon)  # Daily lag
    
    # Drop original columns to avoid redundancy
    data = data.drop([sentiment_column], axis=1)

    # Drop rows with NaN values after shifts
    data = data.dropna()

    # Solve HAR model using the modified data
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    
    return all_test_preds, data


# Rolling window HAR with jumps, with window = train_win_size
def har_j(data, train_win_size, horizon, rv_column, bpv_column, verbose):
    print(f'Running HAR-j benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, bpv_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    jump_at_t = np.maximum(data[rv_column] - data[bpv_column], 0)
    data['j_d'] = jump_at_t.shift(horizon)
    data = data.drop(bpv_column, axis=1)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def har_j_sentiment(data, train_win_size, horizon, rv_column, bpv_column, sentiment_column, verbose):
    print(f'Running HAR-j benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    # Select the relevant columns, including sentiment
    data = data[[rv_column, bpv_column, sentiment_column]].copy()
    
    # Prepare features: lagged realized volatility, rolling means, and jump
    data['rv_d'] = data[rv_column].shift(horizon)  # daily lag
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)  # 5-day rolling mean
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)  # 22-day rolling mean
    
    # Calculate jumps based on RV and BPV (Bi-power variation)
    jump_at_t = np.maximum(data[rv_column] - data[bpv_column], 0)
    data['j_d'] = jump_at_t.shift(horizon)  # jump term for daily horizon
    
    # Drop the BPV column and handle missing values
    data = data.drop(bpv_column, axis=1)
    #data = data.dropna()
    data['sentiment_d'] = data[sentiment_column].shift(horizon)

    data = data.drop(sentiment_column, axis=1)
    # Drop any additional features you don't want to include in the model, if necessary
    data = data.dropna()  # Clean up any rows with NaN values after creating new features
    
    # Use the function `solve_har_model` to train the model using the features prepared
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    
    return all_test_preds, data


# Rolling window CHAR, with window = train_win_size
def char(data, train_win_size, horizon, rv_column, bpv_column, verbose):
    print(f'Running CHAR benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, bpv_column]].copy()
    data['bpv_d'] = data[bpv_column].shift(horizon)
    data['bpv_w'] = data[bpv_column].rolling(window=5).mean().shift(horizon)
    data['bpv_m'] = data[bpv_column].rolling(window=22).mean().shift(horizon)
    data = data.drop(bpv_column, axis=1)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def char_sent(data, train_win_size, horizon, rv_column, bpv_column, sentiment_column, verbose):
    """
    CHAR benchmark with sentiment integration.
    
    Parameters:
    - data: DataFrame containing the input features.
    - train_win_size: Size of the training window.
    - horizon: Forecast horizon.
    - rv_column: Column name for realized volatility (target variable).
    - bpv_column: Column name for bipower variation feature.
    - sentiment_column: Column name for sentiment scores.
    - verbose: Whether to print verbose output.
    """
    print(f'Running CHAR benchmark for horizon = {horizon}') if verbose else None

    # Check that data length allows for train_win_size and horizon
    assert len(data) - horizon >= train_win_size

    # Create a copy of relevant columns
    data = data[[rv_column, bpv_column, sentiment_column]].copy()
    
    # Lagged sentiment and rolling averages
    data['sentiment_d'] = data[sentiment_column].shift(horizon)  # Lagged sentiment
  #  data['sentiment_w'] = data[sentiment_column].rolling(window=5).mean().shift(horizon)  # Weekly avg
  #  data['sentiment_m'] = data[sentiment_column].rolling(window=22).mean().shift(horizon)  # Monthly avg
    
    # Lagged bpv and rolling averages
    data['bpv_d'] = data[bpv_column].shift(horizon)  # Lagged bpv
    data['bpv_w'] = data[bpv_column].rolling(window=5).mean().shift(horizon)  # Weekly avg
    data['bpv_m'] = data[bpv_column].rolling(window=22).mean().shift(horizon)  # Monthly avg

    # Drop original bpv and sentiment columns
    data = data.drop([bpv_column, sentiment_column], axis=1)
    
    # Drop rows with NaN values after shifts
    data = data.dropna()

    # Solve HAR model using the modified data
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    
    return all_test_preds, data


# Rolling window semi-variance (SHAR), with window = train_win_size
def shar(data, train_win_size, horizon, rv_column, rv_pos_column, rv_neg_column, verbose):
    print(f'Running SHAR benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, rv_pos_column, rv_neg_column]].copy()
    data[rv_pos_column] = data[rv_pos_column].shift(horizon)
    data[rv_neg_column] = data[rv_neg_column].shift(horizon)
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon) #####################
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def shar_sent(data, train_win_size, horizon, rv_column, rv_pos_column, rv_neg_column, sentiment_column, verbose):
    print(f'Running SHAR benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    # Copy the relevant columns, including the sentiment column
    data = data[[rv_column, rv_pos_column, rv_neg_column, sentiment_column]].copy()
    
    # Shift the positive and negative returns by the horizon
    data[rv_pos_column] = data[rv_pos_column].shift(horizon)
    data[rv_neg_column] = data[rv_neg_column].shift(horizon)
    
    # Create rolling features for RV and sentiment
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    
    # Create rolling averages for sentiment (you can adjust the window size as needed)
    data['sentiment_d'] = data[sentiment_column].shift(horizon)
    data = data.drop(sentiment_column, axis=1)
    
    # Drop rows with missing values
    data = data.dropna()
    
    # Solve model (ensure that your model handles the added sentiment feature)
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    
    return all_test_preds, data



# Rolling window ARQ with window = train_win_size
def arq(data, train_win_size, horizon, rv_column, rq_column, verbose):
    print(f'Running ARQ benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, rq_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rq_d'] = np.sqrt(data[rq_column].shift(horizon)) * data['rv_d']
    data = data.drop(rq_column, axis=1)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


# Rolling window ARQ with window = train_win_size
def arq_sentiment(data, train_win_size, horizon, rv_column, rq_column, sentiment_column, verbose):
    print(f'Running ARQ benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, rq_column, sentiment_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rq_d'] = np.sqrt(data[rq_column].shift(horizon)) * data['rv_d']
    data['sentiment_d'] = data[sentiment_column].shift(horizon)
    data = data.drop(rq_column, axis=1)
    data = data.drop(sentiment_column, axis=1)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


# Rolling window HARQ with window = train_win_size
def harq(data, train_win_size, horizon, rv_column, rq_column, verbose):
    print(f'Running HARQ benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, rq_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rq_d'] = np.sqrt(data[rq_column].shift(horizon)) * data['rv_d']
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    data = data.drop(rq_column, axis=1)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def harq_with_sentiment(data, train_win_size, horizon, rv_column, rq_column, sentiment_column, verbose):
    print(f'Running HARQ benchmark with sentiment for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size

    # Select and copy relevant columns
    data = data[[rv_column, rq_column, sentiment_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rq_d'] = np.sqrt(data[rq_column].shift(horizon)) * data['rv_d']
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    
    # Include the sentiment feature
    data['sentiment'] = data[sentiment_column].shift(horizon)

    # Drop unnecessary columns and handle missing data
    data = data.drop(rq_column, axis=1)
    data = data.drop(sentiment_column, axis=1)
    data = data.dropna()

    # Solve the HAR model
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data




# Rolling window HARQ-F with window = train_win_size
def harq_f(data, train_win_size, horizon, rv_column, rq_column, verbose):
    print(f'Running HARQF benchmark for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size
    
    data = data[[rv_column, rq_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rq_d'] = np.sqrt(data[rq_column].shift(horizon)) * data['rv_d']
    
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rq_w'] = np.sqrt(data[rq_column].rolling(window=5).mean().shift(horizon)) * data['rv_w']
    
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    data['rq_m'] = np.sqrt(data[rq_column].rolling(window=22).mean().shift(horizon)) * data['rv_m']
    
    data = data.drop(rq_column, axis=1)
    data = data.dropna()
    
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data


def harqf_with_sentiment(data, train_win_size, horizon, rv_column, rq_column, sentiment_column, verbose):
    print(f'Running HARQ benchmark with sentiment for horizon = {horizon}') if verbose else None

    assert len(data) - horizon >= train_win_size

    # Select and copy relevant columns
    data = data[[rv_column, rq_column, sentiment_column]].copy()
    data['rv_d'] = data[rv_column].shift(horizon)
    data['rq_d'] = np.sqrt(data[rq_column].shift(horizon)) * data['rv_d']
    data['rv_w'] = data[rv_column].rolling(window=5).mean().shift(horizon)
    data['rq_w'] = np.sqrt(data[rq_column].rolling(window=5).mean().shift(horizon)) * data['rv_w']
    data['rv_m'] = data[rv_column].rolling(window=22).mean().shift(horizon)
    data['rq_m'] = np.sqrt(data[rq_column].rolling(window=22).mean().shift(horizon)) * data['rv_m']
    
    # Include the sentiment feature
    data['sentiment'] = data[sentiment_column].shift(horizon)

    # Drop unnecessary columns and handle missing data
    data = data.drop(rq_column, axis=1)
    data = data.drop(sentiment_column, axis=1)
    data = data.dropna()

    # Solve the HAR model
    all_test_preds = solve_har_model(data, rv_column, window_size=train_win_size)
    return all_test_preds, data



def solve_har_model(data, rv_column, window_size):
    all_test_preds = []
    for sample in data.rolling(window=window_size + 1):
        if len(sample) == window_size + 1:
            y = sample[rv_column]
            x = sample.drop(rv_column, axis=1)
            x = sm.add_constant(x)
            xtrn = x.iloc[:-1]
            xtst = x.iloc[-1:]
            ytrn = y.iloc[:-1]
            ytst = y.iloc[-1:]
            test_pred = ytst.to_frame()
            model = sm.OLS(ytrn, xtrn).fit()
            #print(model.summary())
            test_pred.loc[ytst.index, 'pred'] = model.predict(xtst)
            all_test_preds.append(test_pred)
    
    return pd.concat(all_test_preds, axis=0)

def calculate_qlike(actual, predicted):
    """
    Compute the QLIKE (Quantile Logarithmic Error) metric with adjustments.
    
    Parameters:
    actual (array-like): True values (actuals).
    predicted (array-like): Predicted values (forecasts).
    
    Returns:
    float: QLIKE score.
    """
    epsilon = 1e-6  # Small constant to avoid instability
    actual, predicted = np.array(actual), np.array(predicted)
    
    # Ensure predicted values are always positive and within a reasonable range
    predicted = np.maximum(predicted, epsilon)  # Avoid zero or negative predictions
    
    qlike = np.mean(actual / predicted - np.log(actual / predicted) - 1)
    
    return qlike

def calculate_qlike_with_adjustment(actual, predicted):
    epsilon = 1e-6
    min_rv = np.min(actual)
    max_rv = np.max(actual)
    mean_rv = np.mean(actual)

    adjusted_predicted = np.where(predicted < min_rv, mean_rv, predicted)
    adjusted_predicted = np.where(adjusted_predicted > max_rv, mean_rv, adjusted_predicted)

    qlike = np.mean(
        (actual + epsilon) / (adjusted_predicted + epsilon) 
        - np.log((actual + epsilon) / (adjusted_predicted + epsilon)) 
        - 1
    )
    return qlike

pred, df = char_sent(data, 2484, 1, 'RV', 'BVP', 'count', True)
#pred, df = har_j(data, 2484, 1, 'RV', 'BVP', True)
#har(data, 2486, 5, 'RV', True)
#char(data, train_win_size, horizon, rv_column, bpv_column, verbose)
#shar(data, train_win_size, horizon, rv_column, rv_pos_column, rv_neg_column, verbose)
#arq(data, train_win_size, horizon, rv_column, rq_column, verbose)
#ar1(data, train_win_size, horizon, rv_column, verbose)



# Assuming df3 is your dataframe with columns 'RV' (actual values) and 'pred' (predicted values)
actual = pred['RV'].values
predicted = pred['pred'].values

# Apply a filter to include only positive predicted values
positive_mask = predicted > 0
actual_filtered = actual[positive_mask]
predicted_filtered = predicted[positive_mask]

# Avoid division by zero and log(0) issues by adding a small epsilon
epsilon = 1e-6

# Calculate metrics
mse = mean_squared_error(actual, predicted)
mae = mean_absolute_error(actual_filtered, predicted_filtered)
r2 = r2_score(actual_filtered, predicted_filtered)
rmse = np.sqrt(mse)
mape = np.mean(np.abs((actual_filtered - predicted_filtered) / actual_filtered)) * 100

# Calculate QLIKE using adjusted formula with epsilon
qlike = calculate_qlike_with_adjustment(actual, predicted)

# Print the results
print(f"Metrics calculated for positive predicted values only:")
print(f"Mean Squared Error (MSE): {mse}")
print(f"Mean Absolute Error (MAE): {mae:.4f}")
print(f"R-squared (R²): {r2:.4f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
print(f"Quasi-Likelihood (QLIKE): {qlike:.4f}")
print(f"Quasi-Likelihood (MAPE): {mape:.4f}")