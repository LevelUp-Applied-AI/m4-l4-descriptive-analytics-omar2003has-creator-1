Student Performance Analysis Report - HTU

Dataset Description
The dataset contains 2000 student records from Hashemite Technical University. It includes academic data such as GPA, study hours, attendance, and internship status across five departments.

Data Cleaning and Quality:
Shape: 2000 rows, 10 columns.
Handling Missing Values:
For commute_minutes, we imputed missing values using the median.
For study_hours_weekly, we removed rows with missing values as they were a small percentage of the data.

Key Distribution Findings
GPA Distribution: The GPA is left-skewed, with most students clustering between 2.5 and 3.5.
Department Performance: GPA distributions are relatively consistent across departments.
Scholarships: Merit and Athletic scholarships are the most common among students.

Notable Correlations
Strongest Correlation: A significant positive correlation exists between study hours and GPA.
Observation: Higher attendance percentages also correlate positively with better academic performance.

Hypothesis Test Results

Hypothesis 1: Internship Impact on GPA
Test Type: Independent Samples T-test.
Results: T-statistic = 13.56, P-value = 0.0000.
Effect Size: Cohen's d = 0.66.
Interpretation: Statistically significant. Students with internships have significantly higher GPAs.

Hypothesis 2: Scholarship vs Department
Test Type: Chi-Square Test.
Results: Chi-Square = 13.94, P-value = 0.3040.
Interpretation: Not statistically significant. Scholarship status is not associated with a specific department.

Actionable Recommendations

Expand Internship Programs: Since internships are strongly linked to higher performance.

Support Low-Study Groups: Focus on students with low study hours as it predicts GPA.

Departmental Resources: Further investigation into department-specific attendance trends.