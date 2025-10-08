#!/bin/bash

# Quick run script for Parquet Visualizer

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Run the application
echo "🚀 Starting Parquet Visualizer..."
streamlit run app.py
