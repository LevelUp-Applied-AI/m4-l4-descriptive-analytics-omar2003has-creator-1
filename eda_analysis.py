import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

def load_and_profile(filepath):
    df = pd.read_csv(filepath)
    
    df['commute_minutes'] = df['commute_minutes'].fillna(df['commute_minutes'].median())
    df = df.dropna(subset=['study_hours_weekly'])

    with open("output/data_profile.txt", "w") as f:
        f.write(f"Dataset Shape: {df.shape}\n\n")
        f.write("--- Data Types ---\n")
        f.write(str(df.dtypes) + "\n\n")
        f.write("--- Missing Values ---\n")
        f.write(str(df.isnull().sum()) + "\n\n")
        f.write("--- Descriptive Statistics ---\n")
        f.write(str(df.describe()) + "\n")
    
    return df

def plot_distributions(df):
    plt.figure(figsize=(8, 6))
    sns.histplot(df['gpa'], kde=True, color='teal')
    plt.title('GPA Distribution Analysis')
    plt.savefig('output/gpa_distribution.png')
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.boxplot(x='department', y='gpa', data=df, palette='Set2')
    plt.title('GPA by Department Comparison')
    plt.savefig('output/gpa_by_department.png')
    plt.close()

    plt.figure(figsize=(8, 6))
    sns.countplot(x='scholarship', data=df, palette='viridis')
    plt.title('Scholarship Distribution')
    plt.xticks(rotation=45)
    plt.savefig('output/scholarship_distribution.png')
    plt.close()

def plot_correlations(df):
    numeric_df = df.select_dtypes(include=[np.number])
    corr_matrix = numeric_df.corr()

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.savefig('output/correlation_heatmap.png')
    plt.close()

    plt.figure(figsize=(8, 6))
    sns.scatterplot(x='study_hours_weekly', y='gpa', data=df, alpha=0.5)
    plt.title('Study Hours vs GPA')
    plt.savefig('output/study_vs_gpa_scatter.png')
    plt.close()

def run_hypothesis_tests(df):
    group_yes = df[df['has_internship'] == 'Yes']['gpa']
    group_no = df[df['has_internship'] == 'No']['gpa']
    t_stat, p_val = stats.ttest_ind(group_yes, group_no)
    
    mean_diff = group_yes.mean() - group_no.mean()
    pooled_std = pd.concat([group_yes, group_no]).std()
    cohen_d = mean_diff / pooled_std
    
    print(f"T-statistic: {t_stat:.4f}, P-value: {p_val:.4f}")
    print(f"Cohen's d: {cohen_d:.4f}")
    
    contingency_table = pd.crosstab(df['scholarship'], df['department'])
    chi2, chi2_p, dof, expected = stats.chi2_contingency(contingency_table)
    
    print(f"Chi-Square: {chi2:.4f}, P-value: {chi2_p:.4f}")

    return {"t_stat": t_stat, "p_val": p_val}

def main():
    os.makedirs("output", exist_ok=True)

    df = load_and_profile('data/student_performance.csv')

    plot_distributions(df)
    plot_correlations(df)
    run_hypothesis_tests(df)

if __name__ == "__main__":
    main()