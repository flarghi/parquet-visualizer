"""
Configuration constants for the Parquet Visualizer application.
"""

# Application metadata
APP_TITLE = "Parquet File Visualizer"
APP_ICON = "📊"
APP_VERSION = "1.0.0"

# UI Configuration
DEFAULT_ROW_LIMIT = 1000
MIN_ROW_LIMIT = 100
MAX_ROW_LIMIT = 100000
ROW_LIMIT_STEP = 100

DEFAULT_COLUMNS_TO_SHOW = 10
DEFAULT_TABLE_HEIGHT = 400

# File size limits (in bytes)
MAX_FILE_SIZE = 500 * 1024 * 1024  # 500 MB

# Statistics
MAX_FILTER_COLUMNS = 6
TOP_VALUES_TO_SHOW = 20

# Visualization
HISTOGRAM_BINS = 50
MAX_CATEGORIES_IN_CHART = 20

# Export
EXPORT_FORMATS = ["CSV", "JSON", "Excel"]

# Theme colors
PRIMARY_COLOR = "#1f77b4"
BACKGROUND_COLOR = "#FFFFFF"
SECONDARY_BACKGROUND_COLOR = "#f0f2f6"

# Caching
CACHE_TTL = 3600  # 1 hour in seconds
