import os
import google.generativeai as genai
import pandas as pd
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
import json

# Load MCP config
with open("C:/Projects/nhat-python/DOCKER/excel_analysis.json", "r") as f:
    config = json.load(f)

def analyze_excel(file_path, schema_hint=None):
    # Read Excel
    df = pd.read_excel(file_path)

    # If schema_hint exists, map columns
    if schema_hint:
        df = df.rename(columns=schema_hint)

    # Try matching with MCP memory schemas
    for schema_name, columns in config["memory"]["schemas"].items():
        if all(col in df.columns for col in columns):
            print(f"Matched schema: {schema_name}")
            return df.to_dict(orient="records")

    print("No schema matched, returning raw data")
    return df.to_dict(orient="records")

# Example usage
data = analyze_excel("capbudg.xls", schema_hint={"Value": "Amount"})
print(data[:5])
