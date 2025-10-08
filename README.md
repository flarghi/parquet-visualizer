# Parquet Visualizer 📊

A powerful and intuitive Streamlit web application for visualizing and exploring Parquet files.

## Features

### Core Functionality
- ✅ **File Upload**: Easy-to-use widget for uploading .parquet files
- ✅ **Metadata Display**: View comprehensive file metadata including schema, row count, file size, and column types
- ✅ **Interactive Data Table**: Native Streamlit dataframe component with sorting and filtering
- ✅ **Column Selection**: Multiselect widget to show/hide specific columns
- ✅ **Row Pagination**: Slider to control how many rows to display (100 to 100,000)
- ✅ **Search & Filter**: Text-based filtering for string/object columns
- ✅ **Column Statistics**: Automatic calculation of min, max, mean, median, std dev, and null counts

### Advanced Features
- 📥 **Export Capabilities**: Export filtered data as CSV, JSON, or Excel
- 📊 **Data Visualizations**: 
  - Histograms for numeric columns
  - Box plots for distribution analysis
  - Bar charts for categorical data
- 🎨 **Professional UI**: Clean, well-organized interface with custom styling
- ⚡ **Performance Optimized**: Uses `st.cache_data` for efficient data loading
- 🛡️ **Error Handling**: Robust error handling for invalid files
- 📱 **Responsive Layout**: Wide layout with expandable sections

## Technical Implementation

### Technologies Used
- **Streamlit**: Web application framework
- **PyArrow**: Efficient Parquet file reading (not pandas.read_parquet)
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **OpenPyXL**: Excel export functionality

### Performance Features
- Lazy loading: Only loads selected columns
- Row limiting: Prevents loading entire file into memory
- Caching: Smart caching of metadata and data
- Streaming: Uses PyArrow for efficient file reading

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd parquet-visualizer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the application:
```bash
streamlit run app.py
```

2. Open your browser (usually opens automatically at `http://localhost:8501`)

3. Upload a Parquet file using the sidebar

4. Explore your data:
   - View metadata and schema
   - Select columns to display
   - Adjust the number of rows to load
   - Filter data using search boxes
   - View statistics and visualizations
   - Export filtered data

## Application Structure

```
parquet-visualizer/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Key Functions

### `load_parquet_metadata(uploaded_file)`
Loads and caches parquet file metadata without loading the entire file. Extracts schema, row count, row groups, and column types.

### `load_parquet_data(uploaded_file, selected_columns, max_rows)`
Loads parquet data with optional column and row filtering for memory efficiency.

### `display_metadata(metadata)`
Displays file metadata in a clean, organized format with metrics and expandable sections.

### `display_column_statistics(df)`
Calculates and displays comprehensive statistics for all columns:
- Numeric columns: min, max, mean, median, standard deviation
- Text columns: unique values, most common value
- All columns: null count and percentage

### `apply_filters(df, filters)`
Applies text-based filters to dataframe columns for data exploration.

### `create_visualizations(df, selected_column)`
Generates appropriate visualizations based on column data type:
- Histograms and box plots for numeric data
- Bar charts for categorical data

## Error Handling

The application includes comprehensive error handling:
- Invalid Parquet file detection
- Graceful handling of empty files
- Clear error messages for users
- Safe type conversions for filtering

## Performance Tips

1. **Large Files**: Start with a smaller row limit (1,000-10,000 rows) and increase as needed
2. **Column Selection**: Select only the columns you need to reduce memory usage
3. **Filtering**: Apply filters to reduce the dataset before exporting
4. **Visualizations**: Visualizations work on the filtered dataset, so filter first for better performance

## Browser Compatibility

Works best with modern browsers:
- Chrome/Edge (recommended)
- Firefox
- Safari

## Theme Support

The application supports both light and dark themes. Toggle the theme using:
- Click the hamburger menu (☰) in the top right
- Select "Settings"
- Choose your preferred theme

## Future Enhancements

Potential features for future versions:
- Support for partitioned Parquet files
- Advanced filtering (numeric ranges, date ranges)
- Column correlation analysis
- Data quality reports
- Multi-file comparison
- SQL-like query interface
- Pivot table functionality

## Troubleshooting

### Issue: Application won't start
**Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

### Issue: Large file causes memory issues
**Solution**: Reduce the number of rows loaded using the slider, and select fewer columns

### Issue: Visualizations not displaying
**Solution**: Ensure Plotly is installed and the column has valid data

## License

MIT License - feel free to use and modify for your needs.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Built with ❤️ using Streamlit and PyArrow
