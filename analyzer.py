import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Pehle ek Dummy Data (CSV) banate hain taaki test kar sakein
def create_dummy_data():
    data = {
        'ID': range(1, 101),
        'Age': np.random.randint(18, 60, 100),
        'Salary': np.random.randint(30000, 120000, 100),
        'Score': np.random.uniform(50.0, 100.0, 100)
    }
    df = pd.DataFrame(data)
    
    # Jaan boojh kar kuch missing values daal rahe hain (data cleaning check karne ke liye)
    df.loc[10:15, 'Salary'] = np.nan 
    df.loc[40:45, 'Age'] = np.nan
    
    df.to_csv('dummy_data.csv', index=False)
    print("Dummy dataset 'dummy_data.csv' ban gaya hai!\n")

# 2. Data analyze and clean 
def analyze_and_clean():
    # File load 
    print("--- Data Load Ho Raha Hai ---")
    df = pd.read_csv('dummy_data.csv')
    
    # Missing values check 
    print("\n--- Missing Values Check ---")
    print(df.isnull().sum())
    
    # Missing values ko unke 'Mean' (average) se fill karna (Basic Cleaning)
    df['Salary'].fillna(df['Salary'].mean(), inplace=True)
    df['Age'].fillna(df['Age'].mean(), inplace=True)
    
    print("\n--- Cleaning Ke Baad Missing Values ---")
    print(df.isnull().sum())
    
    # make graph 
    print("\n--- Graph Ban Raha Hai ---")
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Salary'], bins=20, kde=True, color='blue')
    plt.title('Salary Distribution')
    plt.xlabel('Salary')
    plt.ylabel('Count')

    print("\n--second graph (Age vs sallery)")
    plt.figure(figsize=(8,5))
    sns.scatterplot(x='Age', y='Salary', data=df, color='red', alpha=0.7)
    plt.title('more Age more Salery?')
    plt.xlabel('Age(years)')
    plt.ylabel('Salary')
    plt.show()
     

# Code run....
if __name__ == "__main__":
    create_dummy_data()
    analyze_and_clean()