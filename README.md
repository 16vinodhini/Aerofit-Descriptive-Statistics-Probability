# Aerofit – Customer Analysis

# 1. Project Overview

This project analyzes customer data for Aerofit, a fitness equipment company that offers three treadmill products. The objective is to understand customer demographics, purchasing preferences and product usage patterns using Python and statistical analysis.

# 2. Business Problem

Aerofit wants to understand how customer characteristics and preferences vary across its three treadmill products.

The analysis explores customer demographics, income, fitness levels and product preferences to support better customer segmentation and marketing decisions.

# 3. Project Objectives

- Understand customer demographics.
- Analyze customer preferences across three treadmill products.
- Explore relationships between customer characteristics and product choices.
- Apply descriptive statistics and probability concepts.
- Generate actionable business recommendations.

# 4. Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Google Colab

# 5. Statistical Concepts

- Descriptive Statistics
- Probability
- Exploratory Data Analysis (EDA)
- Customer Segmentation

# 6. Dataset Overview

The dataset contains 180 customer records covering three treadmill products.

# 7. Expected Business Outcomes

- Better understanding of customer segments.
- Identification of product preferences.
- Improved customer-targeted marketing strategies.
- Data-driven product positioning.

# 8. Project Structure

Aerofit-Customer-Segmentation/
│
├── README.md
│
├── Dataset/
│
├── Python_Analysis/
│   ├── 01_data_understanding.py
│   ├── 02_customer_demographic_analysis.py
│   ├── 03_product_analysis.py
│   ├── 04_purchase_pattern_analysis.py
│   ├── 05_probability_analysis.py
│   └── 06_customer_segmentation.py
│
├── Business_Insights/
│   └── key_findings.md
│
└── Recommendations/
    └── business_recommendations.md

# 9. Key Skills Demonstrated

- Python programming
- Data cleaning and exploration
- Exploratory Data Analysis (EDA)
- Descriptive statistics
- Probability analysis
- Customer segmentation
- Business recommendations

# 10. Conclusion

This project demonstrates how customer data can be analysed to understand product preferences and support data-driven marketing decisions.

# AI-Assisted Approach

# Generative AI tools were used to support the project workflow.

- Used AI to understand dataset features and analysis requirements.
- Used AI to assist with Python code generation and debugging.
- Used AI to explain statistical concepts and EDA findings.
- Explored AI-assisted customer segmentation approaches.
- Verified calculations and insights against the original dataset.

# Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Google Colab
- Generative AI

# Project Outcome

The project explores customer demographics, treadmill product preferences, purchasing patterns and probability to generate data-driven business insights and recommendations.

# Machine Learning – Customer Segmentation

K-Means clustering was applied to identify customer groups based on six numerical features:

- Age
- Education
- Usage
- Fitness
- Income
- Miles

# Model Development

- StandardScaler was used for feature scaling.
- K-Means clustering was tested with 2 to 6 clusters.
- Silhouette Score was used to evaluate clustering quality.
- Two clusters achieved the highest silhouette score (0.4314) among the tested options.

# Customer Segments

Metric| Segment 0| Segment 1
Customers| 141| 39
Average Income| 47,616.77| 75,783.56
Average Usage| 3.07| 4.85
Average Fitness| 2.93| 4.69
Average Miles| 83.94| 172.79

# Key Insight

The analysis identified two groups with different income, fitness and expected usage patterns.

# Evaluation

The silhouette score was used to compare cluster configurations. The selected two-cluster solution is the best among the tested values, not necessarily the globally optimal segmentation.

# Python Analysis

1. 01_data_understanding.py
2. 02_customer_demographic_analysis.py
3. 03_product_analysis.py
4. 04_purchase_pattern_analysis.py
5. 05_probability_analysis.py
6. 06_customer_segmentation.py
7. 07_kmeans_customer_clustering.py
8. 08_customer_segmentation_visualization.py
9. 09_correlation_heatmap.py
10. 10_product_distribution.py
11. 11_income_by_product.py

# Visualizations

- Product Distribution
- Average Income by Product
- Customer Correlation Heatmap
- K-Means Customer Segmentation

# Machine Learning

- K-Means Clustering
- Feature Scaling
- Silhouette Score Evaluation
- Customer Segment Profiling

# AI-Assisted Workflow

- AI-assisted Python development
- Code debugging
- Statistical interpretation
- Business insight generation
- Validation of AI-generated suggestions

# Aerofit Customer Analysis

# Project Overview

This project analyzes customer data from Aerofit's treadmill products (KP281, KP481, and KP781) to understand customer demographics, purchasing patterns, product preferences, and customer segments.

# Business Problem

Aerofit wants to understand how customer characteristics and fitness habits differ across treadmill products. These insights can help the business improve product positioning and marketing strategies.

# Dataset

- 180 customer records
- 9 columns
- Three treadmill products: KP281, KP481, and KP781

# Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Statistics and Probability

# Key Findings

- KP281 has the highest number of customers (80).
- KP781 customers have the highest average income.
- KP781 customers report higher average usage and weekly miles.
- Fitness level and weekly miles show a positive relationship.

# Project Structure

- "Dataset/" – Original dataset
- "Python_Analysis/" – Python analysis scripts
- "Visualizations/" – Project charts
- "Business_Insights/" – Business findings
- "Recommendations/" – Business recommendations
- "AI_Analysis/" – AI prompts and validation notes

# Conclusion

The analysis highlights differences in customer profiles and product usage across Aerofit's treadmill categories. These findings can support more informed product positioning and customer-targeting decisions.

## Visualizations

- [Product Distribution](Visualizations/product_distribution.png)
- [Age Distribution by Product](Visualizations/age_distribution_by_product.png)
- [Gender Distribution by Product](Visualizations/gender_distribution_by_product.png)
- [Average Income by Product](Visualizations/income_by_product.png)
- [Fitness by Product](Visualizations/fitness_by_product.png)
- [Product Usage Analysis](Visualizations/product_usage_analysis.png)
- [Correlation Heatmap](Visualizations/correlation_heatmap.png)
- [Customer Segmentation](Visualizations/customer_segmentation.png)
- https://github.com/16vinodhini/Aerofit-Descriptive-Statistics-Probability/blob/8bff5b32f1270d9a5d9b1eedbaf00684bad6057a/Aerofit%20%20Descriptive%20statistics%20%26%20Probability.pdf
