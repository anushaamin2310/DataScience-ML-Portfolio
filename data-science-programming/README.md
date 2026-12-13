Data Science Programming — Olympic Games Exploratory Data Analysis

Data cleaning, transformation, and visual statistical analysis of historical Olympic Games athlete and medal records (Olympic_Games.csv) in Python (Pandas, NumPy, Seaborn, Matplotlib) from my Data Science Programming module (MSc in Data Analytics, Aston University).

Key Analyses Included

• Data Wrangling & Encoding: Filtered 271,000+ historical records to medal-winning athletes across major National Olympic Committees (NOCs ≥ 25 medals), standardized historical country codes (FRG/GDR -> GER), and encoded categorical features (Sex, Season, Medal point weights).
• Distribution & Frequency Visualisations: Generated histograms and grouped bar charts comparing medal counts across countries, weighted point totals, gender splits, Olympic seasons, and athlete age, height, and weight distributions.
• Anthropometric Feature Engineering & Correlation: Computed athlete Body Mass Index (BMI), visualized Weight vs. Height and BMI vs. Weight scatter distributions by gender, and evaluated feature correlations via a heatmap.
• Cohort & Sport Filtering: Applied gender-specific anthropometric bounds and post-1948 Summer Games filtering to identify top-performing sports (≥ 200 medals).
