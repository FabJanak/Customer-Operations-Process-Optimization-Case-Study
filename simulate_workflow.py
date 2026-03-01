import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

def simulate_workflow(num_customers=100):
    """
    Simulates the customer onboarding workflow before and after process optimization.
    Returns business metrics and generates visualizations for the case study.
    """
    print(f"--- Simulating Onboarding Workflow for {num_customers} Customers ---")
    np.random.seed(42)

    # 1. Simulate Current Workflow (Manual)
    # Times are in hours
    current_data = {
        'Customer_ID': range(1, num_customers + 1),
        'Data_Entry_Time': np.random.normal(loc=2.5, scale=0.5, size=num_customers), # Manual data entry
        'Validation_Time': np.random.normal(loc=1.5, scale=0.3, size=num_customers), # Senior Analyst review
        'Rework_Time': np.where(np.random.rand(num_customers) > 0.7, np.random.normal(loc=1.0, scale=0.2, size=num_customers), 0), # 30% error rate requiring rework
        'Reporting_Delay': np.random.uniform(low=24, high=120, size=num_customers) # Wait until end of week reporting
    }
    df_current = pd.DataFrame(current_data)
    df_current['Total_Processing_Time'] = df_current['Data_Entry_Time'] + df_current['Validation_Time'] + df_current['Rework_Time']
    df_current['Total_Time_To_Value'] = df_current['Total_Processing_Time'] + df_current['Reporting_Delay']

    # 2. Simulate Proposed Workflow (Automated)
    # Using digital intake form and automated CRM rules
    proposed_data = {
        'Customer_ID': range(1, num_customers + 1),
        'Data_Entry_Time': np.zeros(num_customers), # Automated intake (0 hours for analyst)
        'Validation_Time': np.random.normal(loc=0.2, scale=0.05, size=num_customers), # System validation + quick spot check
        'Rework_Time': np.where(np.random.rand(num_customers) > 0.95, np.random.normal(loc=0.5, scale=0.1, size=num_customers), 0), # 5% manual error handling
        'Reporting_Delay': np.zeros(num_customers) # Real-time dashboard (0 delay)
    }
    df_proposed = pd.DataFrame(proposed_data)
    df_proposed['Total_Processing_Time'] = df_proposed['Data_Entry_Time'] + df_proposed['Validation_Time'] + df_proposed['Rework_Time']
    df_proposed['Total_Time_To_Value'] = df_proposed['Total_Processing_Time'] + df_proposed['Reporting_Delay']

    # 3. Calculate Inefficiencies and Impact
    summary = {
        'Metric': [
            'Average Analyst Work Time per Customer (hrs)',
            'Error/Rework Frequency (%)',
            'Average Wait Time for Reporting (hrs)',
            'Total Average Time to Value (hrs)'
        ],
        'Current_State': [
            df_current['Total_Processing_Time'].mean(),
            (df_current['Rework_Time'] > 0).mean() * 100,
            df_current['Reporting_Delay'].mean(),
            df_current['Total_Time_To_Value'].mean()
        ],
        'Proposed_State': [
            df_proposed['Total_Processing_Time'].mean(),
            (df_proposed['Rework_Time'] > 0).mean() * 100,
            df_proposed['Reporting_Delay'].mean(),
            df_proposed['Total_Time_To_Value'].mean()
        ]
    }
    df_summary = pd.DataFrame(summary)
    
    # Calculate % Improvement
    df_summary['Improvement'] = np.where(
        df_summary['Current_State'] > 0,
        ((df_summary['Current_State'] - df_summary['Proposed_State']) / df_summary['Current_State'] * 100).round(1).astype(str) + '%',
        'N/A'
    )

    print("\n--- Impact Analysis Table ---")
    print(df_summary.to_string(index=False))

    # 4. Generate Visualizations
    output_dir = r"c:\Users\HP\Desktop\Customer Operations Process Optimization Case Study"
    
    # Chart 1: Analyst Time Comparison
    plt.figure(figsize=(8, 5))
    categories = ['Current Workflow', 'Proposed Workflow']
    times = [df_current['Total_Processing_Time'].mean(), df_proposed['Total_Processing_Time'].mean()]
    plt.bar(categories, times, color=['#e74c3c', '#2ecc71'])
    plt.title('Average Analyst Processing Time Per Customer')
    plt.ylabel('Hours')
    for i, v in enumerate(times):
        plt.text(i, v + 0.1, f"{v:.2f} hrs", ha='center')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'processing_time_comparison.png'))
    plt.close()

    # Chart 2: Time to Value Comparison
    plt.figure(figsize=(8, 5))
    ttv = [df_current['Total_Time_To_Value'].mean(), df_proposed['Total_Time_To_Value'].mean()]
    plt.bar(categories, ttv, color=['#34495e', '#3498db'])
    plt.title('Total Time to Value (Includes Reporting Delays)')
    plt.ylabel('Hours')
    for i, v in enumerate(ttv):
        plt.text(i, v + 1, f"{v:.2f} hrs", ha='center')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'time_to_value_comparison.png'))
    plt.close()
    
    print(f"\nCharts saved to: {output_dir}")

if __name__ == "__main__":
    simulate_workflow(100)
    print("\nSimulation complete. Review the generated charts for the business presentation.")
