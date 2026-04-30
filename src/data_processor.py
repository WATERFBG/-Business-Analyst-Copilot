"""Data processing module for analyzing uploaded files."""

import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any, List


class DataProcessor:
    """Handles data loading and basic analysis."""
    
    def __init__(self):
        self.df = None
        self.file_name = None
        
    def load_file(self, uploaded_file) -> bool:
        """Load CSV or Excel file."""
        try:
            # Reset file pointer to beginning for Streamlit UploadedFile
            if hasattr(uploaded_file, 'seek'):
                uploaded_file.seek(0)
            
            # Get file extension (case-insensitive)
            file_name = uploaded_file.name.lower()
            
            if file_name.endswith('.csv'):
                # Try different encodings for CSV
                encodings = ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252', 'utf-16']
                for encoding in encodings:
                    try:
                        uploaded_file.seek(0)
                        self.df = pd.read_csv(uploaded_file, encoding=encoding)
                        break
                    except:
                        continue
                else:
                    # If all encodings fail, try without specifying encoding
                    uploaded_file.seek(0)
                    self.df = pd.read_csv(uploaded_file)
                    
            elif file_name.endswith(('.xlsx', '.xls')):
                try:
                    uploaded_file.seek(0)
                    self.df = pd.read_excel(uploaded_file, engine='openpyxl')
                except:
                    # Fallback to default engine if openpyxl fails
                    uploaded_file.seek(0)
                    self.df = pd.read_excel(uploaded_file)
            else:
                # Try to auto-detect format
                try:
                    for encoding in ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']:
                        try:
                            uploaded_file.seek(0)
                            self.df = pd.read_csv(uploaded_file, encoding=encoding)
                            break
                        except:
                            continue
                    else:
                        uploaded_file.seek(0)
                        self.df = pd.read_excel(uploaded_file)
                except:
                    return False
            
            self.file_name = uploaded_file.name
            return True
        except Exception as e:
            print(f"Error loading file: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def get_basic_stats(self) -> Dict[str, Any]:
        """Get basic statistics about the dataset."""
        if self.df is None:
            return {}
        
        return {
            'rows': len(self.df),
            'columns': len(self.df.columns),
            'memory_usage': self.df.memory_usage(deep=True).sum() / 1024 ** 2,  # MB
            'missing_values': self.df.isnull().sum().to_dict(),
            'duplicates': self.df.duplicated().sum(),
        }
    
    def get_column_info(self) -> Dict[str, Any]:
        """Get information about each column."""
        if self.df is None:
            return {}
        
        column_info = {}
        for col in self.df.columns:
            dtype = str(self.df[col].dtype)
            column_info[col] = {
                'dtype': dtype,
                'missing': int(self.df[col].isnull().sum()),
                'unique': int(self.df[col].nunique()),
            }
            
            # Add numeric statistics
            if pd.api.types.is_numeric_dtype(self.df[col]):
                column_info[col].update({
                    'mean': float(self.df[col].mean()),
                    'median': float(self.df[col].median()),
                    'std': float(self.df[col].std()),
                    'min': float(self.df[col].min()),
                    'max': float(self.df[col].max()),
                })
        
        return column_info
    
    def get_numeric_columns(self) -> List[str]:
        """Get list of numeric columns."""
        if self.df is None:
            return []
        return self.df.select_dtypes(include=[np.number]).columns.tolist()
    
    def get_categorical_columns(self) -> List[str]:
        """Get list of categorical columns."""
        if self.df is None:
            return []
        return self.df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    def get_summary_data(self) -> Dict[str, Any]:
        """Get summary statistics for all numeric columns."""
        if self.df is None:
            return {}
        
        numeric_cols = self.get_numeric_columns()
        return self.df[numeric_cols].describe().to_dict() if numeric_cols else {}
    
    def get_correlation_matrix(self) -> np.ndarray:
        """Get correlation matrix for numeric columns."""
        if self.df is None:
            return np.array([])
        
        numeric_cols = self.get_numeric_columns()
        if len(numeric_cols) < 2:
            return np.array([])
        
        return self.df[numeric_cols].corr().values
    
    def get_dataframe(self) -> pd.DataFrame:
        """Get the loaded dataframe."""
        return self.df
    
    def get_top_insights(self) -> List[str]:
        """Generate basic insights from the data."""
        if self.df is None:
            return []
        
        insights = []
        
        # Check for missing values
        missing_pct = (self.df.isnull().sum().sum() / (len(self.df) * len(self.df.columns))) * 100
        if missing_pct > 5:
            insights.append(f"Dataset has {missing_pct:.1f}% missing values")
        
        # Check for duplicates
        if self.df.duplicated().sum() > 0:
            insights.append(f"Found {self.df.duplicated().sum()} duplicate rows")
        
        # Numeric column insights
        numeric_cols = self.get_numeric_columns()
        for col in numeric_cols[:3]:  # Limit to top 3
            skewness = self.df[col].skew()
            if abs(skewness) > 1:
                insights.append(f"Column '{col}' is {'right' if skewness > 0 else 'left'}-skewed")
        
        return insights if insights else ["Dataset loaded successfully"]
