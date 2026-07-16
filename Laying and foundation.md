Data Analysis Workflow 

A robust workflow ensures reproducibility and logical progression from raw data to
actionable insights.

● Step 1: Data Acquisition & Preprocessing: This is the step where the csv file is
prepared from major events and data preprocessing happens. Handling missing
values/numerical values as some of the end dates may not be known/ and changing
the date format are some of the preprocessing to be done on the data.

● Step 2: Exploratory Data Analysis (EDA): Visualizing the raw price and returns
against the event timeline is done here. Identify visual clusters of high volatility
during specific events.

● Step 3: Modeling & Change Point Detection: Apply structural break tests or change
point detection algorithms to statistically validate whether the identified events
coincide with regime shifts in the price mean or volatility. 

● Step 4: Correlation & Impact Assessment: Quantify the strength of association between events and price movements, moving beyond simple observation to testing
for statistical significance.

● Step 5: Insight Generation & Interpretation: Synthesize the model results,
explicitly distinguishing between observed statistical patterns and proven causal
relationships.





Assumptions and Limitations:

Correlation vs. Causality A critical component of the research is the distinction between correlation and causality.
These two concepts are quite different even though they may seem similar. ● Correlation: Suggests that two variables (an event and an oil price shift) move in a related fashion. It does not prove the event caused the price change.

● The "Third Variable" Problem: Many events are correlated with oil prices because
of a hidden third factor (e.g., global economic cycles, monetary policy).

● Causality: To claim an event caused an oil price change, you must demonstrate
temporal precedence (the event occurred before the change) and rule out alternative
explanations. 

Understanding the Model and Data
Before applying models, the data should be investigated for:

● Trend Analysis: Does the price drift upward or downward over long periods? This
suggests non-stationarity.

● Stationarity Testing: Most models (like ARIMA) require stationary data (constant
mean and variance). Augmented Dickey-Fuller (ADF) test must be used to tell which
kind the data is. If the data is non-stationary, it should be differentiated.

● Volatility Patterns: Oil prices exhibit "volatility clustering"—periods of high volatility followed by more high volatility. This informs the need for GARCH (Generalized Autoregressive Conditional Heteroskedasticity) models rather than standard linear models.





Change Point Models

Change point analysis identifies specific moments where the statistical properties (mean or variance) of the price data change significantly.

● Purpose: To mathematically confirm if an event (e.g., a war) created a "structural break" a point where the old rules of the market no longer apply and a new regime begins.





Limitations

Change point detection often identifies when the data changed but not why. It is sensitive to
noise; minor market fluctuations can sometimes be misidentified as structural breaks.