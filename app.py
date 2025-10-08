"""
Parquet File Visualizer - A Streamlit application for exploring Parquet files
"""

import streamlit as st
import pyarrow.parquet as pq
import pandas as pd
import plotly.express as px
from io import BytesIO
import time

# Page configuration
st.set_page_config(
    page_title="Parquet Visualizer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data
def load_parquet_metadata(uploaded_file):
    """
    Load and cache parquet file metadata without loading the entire file.
    
    Args:
        uploaded_file: Streamlit UploadedFile object
    
    Returns:
        dict: Metadata including schema, row count, and file size
    """
    try:
        # Read parquet file from bytes
        parquet_file = pq.ParquetFile(BytesIO(uploaded_file.getvalue()))
        
        # Extract metadata
        schema = parquet_file.schema_arrow  # Use schema_arrow instead of schema
        metadata = {
            'schema_string': str(parquet_file.schema),  # Convert to string for serialization
            'num_rows': parquet_file.metadata.num_rows,
            'num_row_groups': parquet_file.metadata.num_row_groups,
            'file_size': len(uploaded_file.getvalue()),
            'columns': list(parquet_file.schema.names),  # Convert to list
            'column_types': {name: str(schema.field(name).type) 
                           for name in parquet_file.schema.names}
        }
        
        return metadata
    except Exception as e:
        st.error(f"Error reading parquet file: {str(e)}")
        return None


@st.cache_data
def load_parquet_data(uploaded_file, selected_columns=None, max_rows=None):
    """
    Load parquet data with optional column and row filtering.
    
    Args:
        uploaded_file: Streamlit UploadedFile object
        selected_columns: List of columns to load (None for all)
        max_rows: Maximum number of rows to load
    
    Returns:
        pd.DataFrame: Loaded data
    """
    try:
        parquet_file = pq.ParquetFile(BytesIO(uploaded_file.getvalue()))
        
        # Read table with selected columns
        table = parquet_file.read(columns=selected_columns)
        
        # Convert to pandas and limit rows if specified
        df = table.to_pandas()
        
        if max_rows is not None and max_rows > 0:
            df = df.head(max_rows)
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None


def format_file_size(size_bytes):
    """Format file size in human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def display_metadata(metadata):
    """Display parquet file metadata in a formatted way."""
    st.subheader("📋 File Metadata")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Rows", f"{metadata['num_rows']:,}")
    
    with col2:
        st.metric("Columns", len(metadata['columns']))
    
    with col3:
        st.metric("Row Groups", metadata['num_row_groups'])
    
    with col4:
        st.metric("File Size", format_file_size(metadata['file_size']))
    
    # Display schema information
    with st.expander("🔍 View Schema Details"):
        st.text(metadata['schema_string'])
    
    # Display column types
    with st.expander("📊 Column Types"):
        col_df = pd.DataFrame([
            {'Column': col, 'Type': metadata['column_types'][col]}
            for col in metadata['columns']
        ])
        st.dataframe(col_df, use_container_width=True, hide_index=True)


def display_column_statistics(df):
    """Display statistics for all columns in the dataframe."""
    st.subheader("📈 Column Statistics")
    
    stats_list = []
    
    for col in df.columns:
        col_stats = {
            'Column': col,
            'Type': str(df[col].dtype),
            'Non-Null': df[col].count(),
            'Null Count': df[col].isnull().sum(),
            'Null %': f"{(df[col].isnull().sum() / len(df) * 100):.2f}%"
        }
        
        # Add numeric statistics for numeric columns
        if pd.api.types.is_numeric_dtype(df[col]):
            col_stats['Min'] = df[col].min()
            col_stats['Max'] = df[col].max()
            col_stats['Mean'] = f"{df[col].mean():.2f}"
            col_stats['Median'] = f"{df[col].median():.2f}"
            col_stats['Std Dev'] = f"{df[col].std():.2f}"
        else:
            col_stats['Unique Values'] = df[col].nunique()
            if df[col].count() > 0:
                col_stats['Most Common'] = str(df[col].mode().iloc[0]) if len(df[col].mode()) > 0 else 'N/A'
        
        stats_list.append(col_stats)
    
    stats_df = pd.DataFrame(stats_list)
    st.dataframe(stats_df, use_container_width=True, hide_index=True)


def apply_filters(df, filters):
    """Apply text filters to the dataframe."""
    filtered_df = df.copy()
    
    for col, search_term in filters.items():
        if search_term:
            # Convert column to string for searching
            filtered_df = filtered_df[
                filtered_df[col].astype(str).str.contains(search_term, case=False, na=False)
            ]
    
    return filtered_df


def create_visualizations(df, selected_column):
    """Create visualizations for selected columns."""
    if pd.api.types.is_numeric_dtype(df[selected_column]):
        # Histogram for numeric columns
        fig = px.histogram(
            df, 
            x=selected_column, 
            title=f'Distribution of {selected_column}',
            nbins=50
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
        # Box plot
        fig_box = px.box(
            df, 
            y=selected_column, 
            title=f'Box Plot of {selected_column}'
        )
        st.plotly_chart(fig_box, use_container_width=True)
    else:
        # Bar chart for categorical columns (top 20 values)
        value_counts = df[selected_column].value_counts().head(20)
        fig = px.bar(
            x=value_counts.index, 
            y=value_counts.values,
            title=f'Top 20 Values in {selected_column}',
            labels={'x': selected_column, 'y': 'Count'}
        )
        st.plotly_chart(fig, use_container_width=True)


def main():
    """Main application function."""
    
    # Header
    st.markdown('<div class="main-header">📊 Parquet File Visualizer</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Upload and explore Parquet files with ease</div>', unsafe_allow_html=True)
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Upload Parquet File",
            type=['parquet'],
            help="Select a .parquet file to visualize"
        )
        
        if uploaded_file is not None:
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            
            # Theme toggle (Note: This requires Streamlit to be run with theme support)
            st.divider()
            st.caption("💡 Tip: Use the Streamlit menu (☰) to toggle dark/light theme")
    
    # Main content area
    if uploaded_file is None:
        st.info("👈 Please upload a Parquet file to get started")
        
        # Show example usage
        with st.expander("ℹ️ How to Use"):
            st.markdown("""
            ### Getting Started
            1. **Upload** a Parquet file using the file uploader in the sidebar
            2. **Explore** file metadata and schema information
            3. **Select** columns you want to view
            4. **Filter** data using search functionality
            5. **Visualize** data distributions
            6. **Export** filtered data as CSV
            
            ### Features
            - 📋 View comprehensive file metadata
            - 📊 Interactive data table with pagination
            - 🔍 Search and filter capabilities
            - 📈 Automatic statistics calculation
            - 📉 Data visualizations (histograms, box plots)
            - 💾 Export to CSV
            """)
        return
    
    # Load metadata
    with st.spinner("Loading file metadata..."):
        metadata = load_parquet_metadata(uploaded_file)
    
    if metadata is None:
        return
    
    # Display metadata
    display_metadata(metadata)
    
    st.divider()
    
    # Data loading configuration
    st.subheader("🔧 Data Loading Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Column selection
        selected_columns = st.multiselect(
            "Select Columns to Display",
            options=metadata['columns'],
            default=metadata['columns'][:10] if len(metadata['columns']) > 10 else metadata['columns'],
            help="Choose which columns to load and display"
        )
    
    with col2:
        # Row limit
        max_rows = st.slider(
            "Number of Rows to Load",
            min_value=100,
            max_value=min(metadata['num_rows'], 100000),
            value=min(1000, metadata['num_rows']),
            step=100,
            help="Limit the number of rows to load for better performance"
        )
    
    if not selected_columns:
        st.warning("⚠️ Please select at least one column to display")
        return
    
    # Load data
    with st.spinner(f"Loading {max_rows:,} rows..."):
        df = load_parquet_data(uploaded_file, selected_columns, max_rows)
    
    if df is None or df.empty:
        st.error("Failed to load data or data is empty")
        return
    
    st.success(f"✅ Loaded {len(df):,} rows and {len(df.columns)} columns")
    
    st.divider()
    
    # Statistics
    display_column_statistics(df)
    
    st.divider()
    
    # Filtering section
    st.subheader("🔍 Search & Filter")
    
    # Get text columns for filtering
    text_columns = [col for col in df.columns 
                   if df[col].dtype == 'object' or pd.api.types.is_string_dtype(df[col])]
    
    filters = {}
    
    if text_columns:
        filter_cols = st.columns(min(3, len(text_columns)))
        for idx, col in enumerate(text_columns[:6]):  # Limit to 6 filter columns
            with filter_cols[idx % 3]:
                filters[col] = st.text_input(
                    f"Filter {col}",
                    key=f"filter_{col}",
                    help=f"Search in {col} column"
                )
        
        # Apply filters
        filtered_df = apply_filters(df, filters)
        
        if len(filtered_df) < len(df):
            st.info(f"📊 Showing {len(filtered_df):,} of {len(df):,} rows after filtering")
    else:
        filtered_df = df
        st.info("No text columns available for filtering")
    
    st.divider()
    
    # Data display
    st.subheader("📊 Data Table")
    
    # Display options
    col1, col2 = st.columns([3, 1])
    with col1:
        st.caption(f"Displaying {len(filtered_df):,} rows × {len(filtered_df.columns)} columns")
    with col2:
        show_index = st.checkbox("Show Index", value=False)
    
    # Display dataframe
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=not show_index,
        height=400
    )
    
    # Export functionality
    st.divider()
    st.subheader("💾 Export Data")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        export_format = st.selectbox(
            "Export Format",
            options=["CSV", "JSON", "Excel"],
            help="Choose the format for exporting filtered data"
        )
    
    with col2:
        st.write("")  # Spacing
        st.write("")  # Spacing
        
        if export_format == "CSV":
            csv = filtered_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"{uploaded_file.name.replace('.parquet', '')}_filtered.csv",
                mime="text/csv"
            )
        elif export_format == "JSON":
            json_str = filtered_df.to_json(orient='records', indent=2)
            st.download_button(
                label="📥 Download JSON",
                data=json_str,
                file_name=f"{uploaded_file.name.replace('.parquet', '')}_filtered.json",
                mime="application/json"
            )
        else:  # Excel
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                filtered_df.to_excel(writer, index=False, sheet_name='Data')
            excel_data = output.getvalue()
            st.download_button(
                label="📥 Download Excel",
                data=excel_data,
                file_name=f"{uploaded_file.name.replace('.parquet', '')}_filtered.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
    
    # Visualizations
    st.divider()
    st.subheader("📉 Data Visualizations")
    
    viz_column = st.selectbox(
        "Select Column to Visualize",
        options=filtered_df.columns,
        help="Choose a column to create visualizations"
    )
    
    if viz_column:
        with st.spinner("Creating visualizations..."):
            create_visualizations(filtered_df, viz_column)
    
    # Footer
    st.divider()
    st.caption("Built with Streamlit and PyArrow | Parquet Visualizer v1.0")


if __name__ == "__main__":
    main()
