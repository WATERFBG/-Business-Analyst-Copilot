"""Visualization utilities for data analysis."""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from typing import List, Tuple


class Visualizer:
    """Handles creating visualizations for the dashboard."""
    
    @staticmethod
    def set_style():
        """Set the styling for matplotlib and seaborn."""
        sns.set_style("whitegrid")
        sns.set_palette("husl")
        plt.rcParams['figure.figsize'] = (12, 6)
        plt.rcParams['font.size'] = 10
    
    @staticmethod
    def create_distribution_plot(df: pd.DataFrame, column: str) -> Tuple[plt.Figure, plt.Axes]:
        """Create a distribution plot for a numeric column."""
        Visualizer.set_style()
        fig, ax = plt.subplots(figsize=(10, 6))
        
        if pd.api.types.is_numeric_dtype(df[column]):
            ax.hist(df[column].dropna(), bins=30, edgecolor='black', alpha=0.7)
            ax.set_xlabel(column)
            ax.set_ylabel('Frequency')
            ax.set_title(f'Distribution of {column}')
        else:
            value_counts = df[column].value_counts().head(10)
            ax.bar(range(len(value_counts)), value_counts.values)
            ax.set_xticks(range(len(value_counts)))
            ax.set_xticklabels(value_counts.index, rotation=45, ha='right')
            ax.set_ylabel('Count')
            ax.set_title(f'Top Categories in {column}')
        
        plt.tight_layout()
        return fig, ax
    
    @staticmethod
    def create_correlation_heatmap(df: pd.DataFrame) -> Tuple[plt.Figure, plt.Axes]:
        """Create a correlation heatmap for numeric columns."""
        Visualizer.set_style()
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) < 2:
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, 'Not enough numeric columns for correlation', 
                   ha='center', va='center')
            return fig, ax
        
        corr_matrix = df[numeric_cols].corr()
        fig, ax = plt.subplots(figsize=(10, 8))
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                   center=0, ax=ax, cbar_kws={'label': 'Correlation'})
        ax.set_title('Correlation Matrix')
        plt.tight_layout()
        return fig, ax
    
    @staticmethod
    def create_time_series_plot(df: pd.DataFrame, date_col: str, value_col: str) -> Tuple[plt.Figure, plt.Axes]:
        """Create a time series plot."""
        Visualizer.set_style()
        
        try:
            df_sorted = df.sort_values(date_col)
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(df_sorted[date_col], df_sorted[value_col], linewidth=2, marker='o')
            ax.set_xlabel(date_col)
            ax.set_ylabel(value_col)
            ax.set_title(f'{value_col} Over Time')
            plt.xticks(rotation=45)
            plt.tight_layout()
            return fig, ax
        except Exception as e:
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, f'Error creating time series: {str(e)}', 
                   ha='center', va='center')
            return fig, ax
    
    @staticmethod
    def create_boxplot(df: pd.DataFrame, columns: List[str]) -> Tuple[plt.Figure, plt.Axes]:
        """Create a boxplot for numeric columns."""
        Visualizer.set_style()
        
        numeric_cols = [col for col in columns if pd.api.types.is_numeric_dtype(df[col])]
        
        if not numeric_cols:
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, 'No numeric columns to plot', ha='center', va='center')
            return fig, ax
        
        fig, ax = plt.subplots(figsize=(10, 6))
        df[numeric_cols].boxplot(ax=ax)
        ax.set_ylabel('Value')
        ax.set_title('Distribution Comparison (Boxplot)')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        return fig, ax
    
    @staticmethod
    def create_scatter_plot(df: pd.DataFrame, x_col: str, y_col: str) -> Tuple[plt.Figure, plt.Axes]:
        """Create a scatter plot."""
        Visualizer.set_style()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.scatter(df[x_col], df[y_col], alpha=0.6, s=50)
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)
        ax.set_title(f'{x_col} vs {y_col}')
        
        # Add trend line if columns are numeric
        if pd.api.types.is_numeric_dtype(df[x_col]) and pd.api.types.is_numeric_dtype(df[y_col]):
            z = np.polyfit(df[x_col].dropna(), df[y_col].dropna(), 1)
            p = np.poly1d(z)
            ax.plot(df[x_col].sort_values(), p(df[x_col].sort_values()), 
                   "r--", alpha=0.8, linewidth=2, label='Trend')
            ax.legend()
        
        plt.tight_layout()
        return fig, ax
    
    @staticmethod
    def create_missing_data_plot(df: pd.DataFrame) -> Tuple[plt.Figure, plt.Axes]:
        """Create a visualization of missing data."""
        Visualizer.set_style()
        
        missing = df.isnull().sum()
        missing = missing[missing > 0].sort_values(ascending=False)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        if len(missing) > 0:
            missing.plot(kind='barh', ax=ax, color='coral')
            ax.set_xlabel('Number of Missing Values')
            ax.set_title('Missing Data Overview')
        else:
            ax.text(0.5, 0.5, 'No missing values found', ha='center', va='center')
        
        plt.tight_layout()
        return fig, ax
