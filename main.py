"""
Term 2 Data Science Project
Author: Beginner Python Developer
Description: GitHub Machine Learning Repositories Pipeline (Data Collection, Cleaning, SQLite Storage, SQL Analysis, and Visualizations)
"""

import sqlite3
import requests
import pandas as pd
import matplotlib.pyplot as plt

# Set aesthetic style for Matplotlib charts
plt.style.use('seaborn-v0_8' if 'seaborn-v0_8' in plt.style.available else 'default')


# ==============================================================================
# TASK 1: DATA COLLECTION & PREPARATION
# ==============================================================================

def fetch_and_clean_data():
    print("=" * 70)
    print("TASK 1: DATA COLLECTION & PREPARATION")
    print("=" * 70)
    
    # 1. Fetch top 100 ML repos using requests
    url = "https://api.github.com/search/repositories?q=machine+learning&sort=stars&order=desc&per_page=100"
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "Term2-DataScience-StudentProject"
    }
    
    print(f"Fetching data from GitHub API: {url} ...")
    response = requests.get(url, headers=headers, timeout=15)
    
    if response.status_code != 200:
        raise Exception(f"Failed to fetch data from GitHub API. Status code: {response.status_code}, Response: {response.text}")
    
    raw_data = response.json()
    items = raw_data.get("items", [])
    print(f"Successfully retrieved {len(items)} repository records from GitHub API.\n")
    
    # 2. Convert JSON response into a Pandas DataFrame
    df = pd.DataFrame(items)
    
    # 3. Select required columns
    required_cols = [
        'name', 'owner', 'language', 'stargazers_count', 
        'forks_count', 'watchers_count', 'open_issues_count', 
        'created_at', 'updated_at', 'license'
    ]
    df = df[required_cols].copy()
    
    # 4. Extract nested values: 'login' from owner, and 'name' from license
    # Extract owner login
    df['owner'] = df['owner'].apply(
        lambda x: x.get('login') if isinstance(x, dict) and 'login' in x else (str(x) if pd.notna(x) else 'Unknown')
    )
    
    # Extract license name
    df['license'] = df['license'].apply(
        lambda x: x.get('name') if isinstance(x, dict) and 'name' in x and x.get('name') else 'No License'
    )
    
    # 5. Handle missing values: fill null language with "Unknown" and null license with "No License"
    df['language'] = df['language'].fillna('Unknown')
    df['license'] = df['license'].fillna('No License')
    
    # 6. Remove duplicate records based on repository name
    initial_count = len(df)
    df.drop_duplicates(subset=['name'], inplace=True)
    duplicates_removed = initial_count - len(df)
    if duplicates_removed > 0:
        print(f"Removed {duplicates_removed} duplicate repository records.")
    else:
        print("No duplicate repository records found.")
    
    # 7. Format created_at and updated_at to YYYY-MM-DD string slices
    df['created_at'] = df['created_at'].astype(str).str[:10]
    df['updated_at'] = df['updated_at'].astype(str).str[:10]
    
    # 8. Rename columns as required
    df.rename(columns={
        'stargazers_count': 'stars',
        'forks_count': 'forks',
        'watchers_count': 'watchers',
        'open_issues_count': 'open_issues',
        'created_at': 'created_date',
        'updated_at': 'updated_date'
    }, inplace=True)
    
    # 9. Save cleaned DataFrame to 'github_projects.csv'
    csv_file = 'github_projects.csv'
    df.to_csv(csv_file, index=False)
    print(f"Cleaned dataset saved successfully to '{csv_file}'.\n")
    
    # Print verification check
    print("--- DATA VERIFICATION CHECK ---")
    print(f"Dataset Dimensions: {df.shape[0]} rows x {df.shape[1]} columns")
    print("\nDataFrame Info:")
    df.info()
    print("\nFirst 5 Rows of Cleaned Dataset:")
    print(df.head())
    print("\nMissing Values Count per Column:")
    print(df.isnull().sum())
    print("-" * 70 + "\n")
    
    return df


# ==============================================================================
# TASK 2: SQLITE STORAGE, SQL QUERIES & MATPLOTLIB
# ==============================================================================

def store_in_sqlite_and_query(df: pd.DataFrame):
    print("=" * 70)
    print("TASK 2: SQLITE STORAGE & SQL QUERIES")
    print("=" * 70)
    
    db_name = 'github_data.db'
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    print(f"Connected to SQLite database: '{db_name}'")
    
    # Store DataFrame into 'Repositories' table
    df.to_sql('Repositories', conn, if_exists='replace', index=False)
    print("Inserted DataFrame into 'Repositories' table successfully.\n")
    
    # Execute required SQL queries
    queries = [
        (
            "Query 1: Repositories with Stars > 10,000",
            """
            SELECT name, owner, language, stars, forks
            FROM Repositories
            WHERE stars > 10000
            ORDER BY stars DESC;
            """
        ),
        (
            "Query 2: Repositories whose Name contains 'Machine'",
            """
            SELECT name, owner, language, stars, license
            FROM Repositories
            WHERE name LIKE '%Machine%';
            """
        ),
        (
            "Query 3: Python or Jupyter Notebook Repos with Stars > 50,000 (AND, OR)",
            """
            SELECT name, owner, language, stars, forks
            FROM Repositories
            WHERE (language = 'Python' OR language = 'Jupyter Notebook') 
              AND stars > 50000
            ORDER BY stars DESC;
            """
        ),
        (
            "Query 4: Repositories that do NOT have 'No License' and Stars > 40,000 (NOT, AND)",
            """
            SELECT name, owner, license, stars, language
            FROM Repositories
            WHERE NOT (license = 'No License') 
              AND stars > 40000
            ORDER BY stars DESC;
            """
        ),
        (
            "Query 5: Top 10 Repositories by Stars Descending",
            """
            SELECT name, owner, language, stars, forks, open_issues
            FROM Repositories
            ORDER BY stars DESC
            LIMIT 10;
            """
        ),
        (
            "Query 6: Aggregate Statistics (Total Repository Count and Average Stars)",
            """
            SELECT 
                COUNT(*) AS total_repositories,
                ROUND(AVG(stars), 2) AS average_stars,
                MAX(stars) AS max_stars,
                MIN(stars) AS min_stars
            FROM Repositories;
            """
        ),
        (
            "Query 7: Language Grouping with HAVING repo_count > 5 ORDER BY repo_count DESC",
            """
            SELECT 
                language,
                COUNT(*) AS repo_count,
                ROUND(AVG(stars), 2) AS avg_stars
            FROM Repositories
            GROUP BY language
            HAVING repo_count > 5
            ORDER BY repo_count DESC;
            """
        )
    ]
    
    for title, qry in queries:
        print("-" * 70)
        print(title)
        print("SQL Query:")
        print(qry.strip())
        print("Results:")
        result_df = pd.read_sql_query(qry, conn)
        print(result_df.to_string(index=False))
        print()
    
    # -------------------------------------------------------------------------
    # Visualizations using Matplotlib
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("GENERATING MATPLOTLIB VISUALIZATIONS")
    print("=" * 70)
    
    # Visualization 1: 'top_10_starred_repos.png' (Horizontal bar chart)
    top_10_query = "SELECT name, stars FROM Repositories ORDER BY stars DESC LIMIT 10;"
    top_10_df = pd.read_sql_query(top_10_query, conn)
    
    # Reverse so highest is at the top of the horizontal chart
    top_10_df = top_10_df.iloc[::-1]
    
    # Truncate or wrap long repository names for cleaner display
    labels = [name if len(name) <= 35 else name[:32] + '...' for name in top_10_df['name']]
    
    fig, ax = plt.subplots(figsize=(11, 6))
    bars = ax.barh(labels, top_10_df['stars'], color='#2563eb', edgecolor='#1d4ed8', height=0.65)
    
    # Add data labels with thousands separators
    for bar in bars:
        width = bar.get_width()
        ax.annotate(
            f'{int(width):,}',
            xy=(width, bar.get_y() + bar.get_height() / 2),
            xytext=(8, 0),
            textcoords="offset points",
            ha='left', va='center',
            fontsize=9.5, fontweight='bold', color='#1e293b'
        )
        
    ax.set_title('Top 10 Most Starred Machine Learning Repositories on GitHub', fontsize=13, fontweight='bold', pad=15)
    ax.set_xlabel('Number of Stars (Stargazers Count)', fontsize=11, labelpad=10)
    ax.set_ylabel('Repository Name', fontsize=11, labelpad=10)
    ax.grid(axis='x', linestyle='--', alpha=0.6)
    
    # Adjust x-limit to ensure sufficient margin for text annotations
    max_stars = top_10_df['stars'].max()
    ax.set_xlim(0, max_stars * 1.20)
    
    plt.tight_layout()
    chart1_filename = 'top_10_starred_repos.png'
    plt.savefig(chart1_filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Chart 1 saved: '{chart1_filename}'")
    
    # Visualization 2: 'repo_creation_trends.png' (Line chart of repo creation counts per year)
    yearly_query = """
    SELECT 
        SUBSTR(created_date, 1, 4) AS creation_year,
        COUNT(*) AS repo_count
    FROM Repositories
    GROUP BY creation_year
    ORDER BY creation_year ASC;
    """
    yearly_df = pd.read_sql_query(yearly_query, conn)
    
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(yearly_df['creation_year'], yearly_df['repo_count'], marker='o', color='#10b981', linewidth=2.5, markersize=8, markerfacecolor='#047857')
    
    # Add data points labels
    for x, y in zip(yearly_df['creation_year'], yearly_df['repo_count']):
        ax.annotate(
            f'{y}',
            xy=(x, y),
            xytext=(0, 8),
            textcoords="offset points",
            ha='center', va='bottom',
            fontsize=10, fontweight='bold', color='#065f46'
        )
        
    ax.set_title('Machine Learning Repository Creation Trends Per Year', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Year of Creation', fontsize=11, labelpad=10)
    ax.set_ylabel('Number of Repositories Created', fontsize=11, labelpad=10)
    ax.grid(True, linestyle='--', alpha=0.6)
    
    # Adjust y-limit for label visibility
    ax.set_ylim(0, yearly_df['repo_count'].max() + 3)
    
    plt.tight_layout()
    chart2_filename = 'repo_creation_trends.png'
    plt.savefig(chart2_filename, dpi=300)
    plt.close()
    print(f"Chart 2 saved: '{chart2_filename}'")
    
    conn.close()
    print("\nDatabase connection closed. Pipeline execution completed successfully!")


# ==============================================================================
# MAIN EXECUTION ENTRY POINT
# ==============================================================================

if __name__ == '__main__':
    # Execute Task 1
    cleaned_df = fetch_and_clean_data()
    
    # Execute Task 2
    store_in_sqlite_and_query(cleaned_df)
