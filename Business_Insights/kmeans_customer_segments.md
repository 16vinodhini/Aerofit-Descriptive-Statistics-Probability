# K-Means Customer Segmentation

# Objective

Identify customer groups based on demographic and usage characteristics using K-Means clustering.

# Methodology

- Selected six numerical features.
- Standardized the features using StandardScaler.
- Tested cluster counts from 2 to 6.
- Evaluated clusters using the silhouette score.
- Selected 2 clusters among the tested options.

# Results

Metric| Segment 0| Segment 1
Customers| 141| 39
Average income| 47616.77| 75783.56
Average usage| 3.07| 4.85
Average fitness| 2.93| 4.69
Average miles| 83.94| 172.79

# Conclusion

The analysis identified two customer groups with different income, fitness and usage patterns. These segments can support targeted marketing and product positioning.

Validation

The clustering results were generated using the original Aerofit CSV dataset and evaluated using silhouette scores.
