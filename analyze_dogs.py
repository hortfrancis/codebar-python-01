"""
Dog Owners Data Analysis
Analysis of dog owner datasets from Kaggle
"""

import pandas as pd
import sys
import json

def load_data():
    """Load all CSV files"""
    print("📊 Loading dog owner datasets...\n")
    
    try:
        df_2015 = pd.read_csv('20151001hundehalter.csv')
        df_2016 = pd.read_csv('20160307hundehalter.csv')
        df_2017 = pd.read_csv('20170308hundehalter.csv')
        df_types = pd.read_csv('zuordnungstabellehunderassehundetyp.csv')
        
        print(f"✓ 2015 data: {len(df_2015)} records")
        print(f"✓ 2016 data: {len(df_2016)} records")
        print(f"✓ 2017 data: {len(df_2017)} records")
        print(f"✓ Dog type mapping: {len(df_types)} records")
        
        return df_2015, df_2016, df_2017, df_types
    except FileNotFoundError as e:
        print(f"❌ Error: Could not find data files. {e}")
        sys.exit(1)

def explore_dataset(df, year):
    """Explore a single dataset"""
    print(f"\n{'='*60}")
    print(f"📅 {year} Dataset Overview")
    print(f"{'='*60}")
    
    print(f"\n📝 Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    print(f"\n📋 Columns:")
    for col in df.columns:
        print(f"  - {col}")
    
    print(f"\n🔍 First few records:")
    print(df.head())
    
    print(f"\n📊 Data types:")
    print(df.dtypes)
    
    print(f"\n❓ Missing values:")
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("  No missing values!")

def analyze_trends(df_2015, df_2016, df_2017):
    """Analyze trends across years"""
    print(f"\n{'='*60}")
    print(f"📈 Trends Analysis (2015-2017)")
    print(f"{'='*60}")
    
    print(f"\n📊 Total dog owners by year:")
    print(f"  2015: {len(df_2015):,}")
    print(f"  2016: {len(df_2016):,}")
    print(f"  2017: {len(df_2017):,}")
    
    # Calculate growth
    growth_16 = ((len(df_2016) - len(df_2015)) / len(df_2015)) * 100
    growth_17 = ((len(df_2017) - len(df_2016)) / len(df_2016)) * 100
    
    print(f"\n📈 Growth rates:")
    print(f"  2015→2016: {growth_16:+.2f}%")
    print(f"  2016→2017: {growth_17:+.2f}%")

def export_for_web(df_2015, df_2016, df_2017):
    """Export data as JSON for web visualization"""
    print(f"\n📤 Exporting data for web visualization...")
    
    # Get top 10 breeds for each year
    top_breeds_2015 = df_2015['RASSE1'].value_counts().head(10)
    top_breeds_2016 = df_2016['RASSE1'].value_counts().head(10)
    top_breeds_2017 = df_2017['RASSE1'].value_counts().head(10)
    
    data = {
        'years': [2015, 2016, 2017],
        'totals': [len(df_2015), len(df_2016), len(df_2017)],
        'top_breeds_2017': {
            'labels': top_breeds_2017.index.tolist(),
            'values': top_breeds_2017.values.tolist()
        }
    }
    
    with open('dog_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("✓ Data exported to dog_data.json")

def main():
    """Main analysis function"""
    print("🐕 DOG OWNERS DATA ANALYSIS")
    print("="*60)
    
    # Load data
    df_2015, df_2016, df_2017, df_types = load_data()
    
    # Explore each dataset
    explore_dataset(df_2015, "2015")
    explore_dataset(df_2016, "2016")
    explore_dataset(df_2017, "2017")
    
    # Dog types mapping
    print(f"\n{'='*60}")
    print(f"🐾 Dog Type Mapping Table")
    print(f"{'='*60}")
    print(df_types.head(10))
    
    # Analyze trends
    analyze_trends(df_2015, df_2016, df_2017)
    
    # Export data for web
    export_for_web(df_2015, df_2016, df_2017)
    
    print(f"\n{'='*60}")
    print("✅ Analysis complete!")
    print("="*60)

if __name__ == "__main__":
    main()
