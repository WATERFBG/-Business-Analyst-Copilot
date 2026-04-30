# Development Guide 👨‍💻

Guide for developers looking to extend or customize the Business Analyst Copilot.

## Project Architecture

```
Business Analyst Copilot
├── Core Application
│   └── app.py (Main Streamlit app)
├── Modules
│   └── src/
│       ├── data_processor.py    (Data loading & analysis)
│       ├── llm_handler.py       (LLM integration)
│       └── visualizer.py        (Visualization utilities)
├── Configuration
│   ├── .env.example
│   └── requirements.txt
└── Utilities
    └── generate_sample_data.py
```

## Module Reference

### `data_processor.py`
**Purpose**: Handles all data loading and analysis operations

**Key Classes**:
- `DataProcessor` - Main class for data operations

**Key Methods**:
```python
# Loading
load_file(uploaded_file) -> bool

# Statistics
get_basic_stats() -> Dict[str, Any]
get_column_info() -> Dict[str, Any]
get_summary_data() -> Dict[str, Any]

# Analysis
get_numeric_columns() -> List[str]
get_categorical_columns() -> List[str]
get_correlation_matrix() -> np.ndarray
get_top_insights() -> List[str]
```

**Example Usage**:
```python
from src.data_processor import DataProcessor

processor = DataProcessor()
processor.load_file(uploaded_file)
stats = processor.get_basic_stats()
col_info = processor.get_column_info()
```

### `llm_handler.py`
**Purpose**: Manages LLM interactions for AI-powered analysis

**Key Classes**:
- `LLMHandler` - Main class for LLM operations

**Supported Providers**:
- `groq` - Groq API (fast, free)
- `openai` - OpenAI API (requires credits)

**Key Methods**:
```python
# Analysis
generate_insights(df, column_info) -> str
generate_recommendations(df, column_info) -> str
generate_dashboard_summary(df) -> str

# Q&A
answer_question(question, df, column_info) -> str
```

**Example Usage**:
```python
from src.llm_handler import LLMHandler

llm = LLMHandler()
insights = llm.generate_insights(df, column_info)
answer = llm.answer_question("What are trends?", df, column_info)
```

### `visualizer.py`
**Purpose**: Creates data visualizations

**Key Classes**:
- `Visualizer` - Static class with visualization methods

**Key Methods**:
```python
# Plots
create_distribution_plot(df, column)
create_correlation_heatmap(df)
create_boxplot(df, columns)
create_scatter_plot(df, x_col, y_col)
create_time_series_plot(df, date_col, value_col)
create_missing_data_plot(df)
```

**Example Usage**:
```python
from src.visualizer import Visualizer

fig, ax = Visualizer.create_distribution_plot(df, 'Revenue')
st.pyplot(fig)
```

## Customization Guide

### Add a New Visualization

1. Open `src/visualizer.py`
2. Add a new method to the `Visualizer` class:

```python
@staticmethod
def create_custom_plot(df, column):
    """Create custom visualization."""
    Visualizer.set_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    # Your plotting code here
    plt.tight_layout()
    return fig, ax
```

3. Use in `app.py`:
```python
fig, ax = Visualizer.create_custom_plot(processor.df, column)
st.pyplot(fig)
```

### Add a New Analysis Type

1. Open `app.py`
2. Add new function like:

```python
def display_custom_analysis():
    """Display custom analysis."""
    processor = st.session_state.data_processor
    st.markdown("## Custom Analysis")
    # Your analysis code here
```

3. Update `display_sidebar()` to include new mode
4. Update main function to call new display function

### Switch LLM Provider

The application uses environment variables to select provider:

```bash
# .env file
LLM_PROVIDER=groq              # or 'openai'
GROQ_API_KEY=your_key
OPENAI_API_KEY=your_key
```

To support a new provider (e.g., Anthropic):

1. Update `src/llm_handler.py`
2. Add setup in `__init__()` method
3. Implement `_call_llm()` for the new provider

### Extend Data Processor

Add new analysis methods to `DataProcessor` class:

```python
def get_outliers(self, column: str, method='iqr') -> pd.DataFrame:
    """Identify outliers in a column."""
    if method == 'iqr':
        Q1 = self.df[column].quantile(0.25)
        Q3 = self.df[column].quantile(0.75)
        IQR = Q3 - Q1
        return self.df[(self.df[column] < Q1 - 1.5*IQR) | 
                      (self.df[column] > Q3 + 1.5*IQR)]
```

## Common Tasks

### Add a New Page/Feature

1. Create display function in `app.py`:
```python
def display_new_feature():
    st.markdown("## New Feature")
    # Implementation
```

2. Update sidebar radio button options
3. Add case in main function

### Improve Performance

**For Large Datasets**:
- Use `df.sample()` to analyze subsets
- Cache results with `@st.cache_data`
- Use vectorized operations instead of loops

**Example Caching**:
```python
@st.cache_data
def expensive_computation(df):
    # Only runs once per unique input
    return process_data(df)
```

### Add Export Functionality

```python
def export_results(data, format='csv'):
    """Export analysis results."""
    if format == 'csv':
        return data.to_csv(index=False)
    elif format == 'excel':
        return data.to_excel(index=False)
```

## Testing

### Run Unit Tests

Create `tests/` directory and add test files:

```python
# tests/test_data_processor.py
import pytest
from src.data_processor import DataProcessor

def test_load_file():
    processor = DataProcessor()
    assert processor.df is None

def test_basic_stats():
    # Create test data
    processor = DataProcessor()
    # Test statistics
    assert 'rows' in processor.get_basic_stats()
```

Run tests:
```bash
pytest tests/
```

### Manual Testing

1. Generate sample data:
```bash
python generate_sample_data.py
```

2. Run app and test features:
```bash
streamlit run app.py
```

## Performance Optimization

### Data Processing Tips

```python
# Use vectorized operations
df['new_col'] = df['col1'] + df['col2']  # ✅ Good

# Avoid loops
for idx, row in df.iterrows():           # ❌ Slow
    df.at[idx, 'new_col'] = process(row)

# Cache large computations
@st.cache_data
def compute_correlation(df):
    return df.corr()
```

### Memory Management

```python
# Free memory from unused objects
df = df.drop(columns=['unused_col'])

# Use appropriate dtypes
df['id'] = df['id'].astype('int32')      # Instead of int64

# Process in chunks
chunk_size = 10000
for chunk in pd.read_csv('large_file.csv', chunksize=chunk_size):
    process_chunk(chunk)
```

## Debugging

### Enable Debug Mode

Add to `app.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Print Debug Info

```python
st.write("Debug:", processor.df.shape)
st.write("Columns:", processor.df.columns.tolist())
```

### Check Errors

Monitor Streamlit console for Python errors and API responses.

## Deployment

### Streamlit Cloud

1. Push code to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Click "New app"
4. Select repo and branch
5. Add secrets in Settings:
   - `GROQ_API_KEY=...`
   - `OPENAI_API_KEY=...`
   - `LLM_PROVIDER=groq`

### Local Server

```bash
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t analyst-copilot .
docker run -p 8501:8501 analyst-copilot
```

## Best Practices

1. **Error Handling** - Always wrap LLM calls in try-except
2. **User Feedback** - Use `st.spinner()` for long operations
3. **Code Organization** - Keep related functionality together
4. **Documentation** - Add docstrings to all functions
5. **Testing** - Test with different data types and sizes
6. **Performance** - Profile code to find bottlenecks
7. **Security** - Never commit API keys, use `.env`

## Resources

- [Streamlit Docs](https://docs.streamlit.io)
- [Pandas Docs](https://pandas.pydata.org/docs)
- [Groq API Docs](https://console.groq.com/docs)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Matplotlib Docs](https://matplotlib.org)

## Contributing

To contribute improvements:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

---

Happy coding! 🚀
