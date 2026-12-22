# Market Intelligence -- Diagnostic Analytics Report

## Interpretation of Findings

### Dataset Overview

This analysis uses 60 agricultural market records for three crops:
Cucumber, French bean, and Tomato Big. The records cover August,
September, and October. The analysis examines the relationship between
farm-gate and wholesale prices, the farmer's share of retail price, and
the variability of wholesale prices.

> **Data note:** The findings describe only the dataset used for this
> assignment. They should not be treated as verified or representative
> estimates of the entire agricultural market.

------------------------------------------------------------------------

## 1. Correlation Analysis: Farm-Gate Price and Wholesale Price

### Results

Pearson's correlation coefficient was calculated to measure the
relationship between farm-gate price and wholesale price.

  Crop            Correlation (r)            P-value
  ------------- ----------------- ------------------
  Cucumber                  0.876        4.04 × 10⁻⁷
  French bean               0.893        1.19 × 10⁻⁷
  Tomato Big                0.774        6.30 × 10⁻⁵
  **Overall**           **0.941**   **6.72 × 10⁻²⁹**

### Interpretation

The overall correlation coefficient is approximately **0.941**, which
indicates a strong positive relationship between farm-gate prices and
wholesale prices in the dataset. This means that higher farm-gate prices
generally occur alongside higher wholesale prices.

All three crops also show positive correlations. French bean has the
strongest crop-level correlation (approximately 0.893), followed by
Cucumber (0.876) and Tomato Big (0.774).

All reported p-values are below 0.05. Therefore, the correlations are
statistically significant at the 5% significance level. The results
provide evidence of a positive linear association between farm-gate and
wholesale prices. However, correlation does not prove that a change in
one price directly causes a change in the other.

### Scatter Plot Interpretation

The scatter plot shows an upward pattern: records with higher farm-gate
prices generally also have higher wholesale prices. This visual pattern
supports the strong positive overall correlation.

------------------------------------------------------------------------

## 2. Farmer Share Analysis

### Method

Farmer share was calculated using:

**Farmer Share (%) = (Farm-Gate Price ÷ Retail Price) × 100**

The average farmer share was then calculated for each crop and month.

### Results

  Crop            August (%)   September (%)   October (%)
  ------------- ------------ --------------- -------------
  Cucumber             61.14           57.20         59.12
  French bean          52.00           53.01         58.13
  Tomato Big           44.93           47.08         47.89

### Interpretation

The average farmer share differs across crops and months. Cucumber has
the highest average farmer share in all three months, with its highest
value of 61.14% in August. Tomato Big has the lowest average farmer
share in all three months, increasing from 44.93% in August to 47.89% in
October.

French bean shows an increase from 52.00% in August to 58.13% in
October. Cucumber decreases from August to September and then rises in
October. Tomato Big shows a gradual increase across the three months.

These results indicate that the proportion of the retail price received
at the farm-gate level varies by crop and month.

------------------------------------------------------------------------

## 3. Wholesale Price Variability Analysis

### Method

For each crop and month, the mean wholesale price and sample standard
deviation were calculated. The coefficient of variation (CV) was
calculated using:

**CV (%) = (Sample Standard Deviation ÷ Mean Wholesale Price) × 100**

A higher CV indicates greater relative variability, while a lower CV
indicates more stable prices relative to the mean.

### Results

  Crop          Month         Mean Wholesale Price   Sample SD   CV (%)
  ------------- ----------- ---------------------- ----------- --------
  Cucumber      August                       43.14       12.20    28.28
  Cucumber      September                    44.43       11.91    26.82
  Cucumber      October                      47.86       10.43    21.80
  French bean   August                       70.57       11.15    24.61
  French bean   September                    75.00       11.23    24.88
  French bean   October                      76.17       10.00    20.28
  Tomato Big    August                       56.00        8.83    19.20
  Tomato Big    September                    58.00        8.67    19.20
  Tomato Big    October                      61.33        9.06    19.69

### Interpretation

The coefficient of variation shows that relative wholesale price
variability differs across crops and months. Cucumber has the highest CV
in August at 28.28%, indicating the greatest relative variability among
the crop-month groups in this dataset.

Tomato Big has the lowest CV values, approximately 19.20% in August and
September, indicating comparatively lower relative variability. French
bean has CV values between 20.28% and 24.88%. For all three crops,
October has a lower CV than August, although the change for Tomato Big
is very small.

Overall, Cucumber shows greater relative wholesale price variability,
while Tomato Big is comparatively more stable in this dataset.

------------------------------------------------------------------------

## 4. Overall Conclusion

The analysis identifies three main findings. First, farm-gate and
wholesale prices have a strong positive relationship, with an overall
Pearson correlation of approximately 0.941. Second, the average farmer
share of retail price varies by crop and month; Cucumber has the highest
average share, while Tomato Big has the lowest. Third, wholesale price
variability differs across crop-month groups, with Cucumber showing the
highest relative variability and Tomato Big showing comparatively lower
variability.

These findings help describe price relationships, farmer share, and
wholesale price stability within the 60 records analyzed. Since the
results are limited to this assignment dataset, further analysis using a
larger and more representative set of market observations would be
needed before drawing conclusions about the wider agricultural market.

------------------------------------------------------------------------

## 5. Charts to Include

-   **Investigation 1:** Scatter plot titled *Relationship Between
    Farm-Gate Price and Wholesale Price*.
-   **Investigation 2:** Grouped column chart titled *Average Farmer
    Share by Crop and Month*.
-   **Investigation 3:** Column chart titled *Wholesale Price
    Variability by Crop and Month*.
