
import pandas as pd
import numpy as np

def process_temperature_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Processes raw temperature data from ROV sensors.
    Assumes 'temperature' column exists and handles basic cleaning.
    """
    # This is a new comment for the PR
    if 'temperature' not in data.columns:
        raise ValueError("DataFrame must contain a 'temperature' column.")
    
    # Example: Fill null values with the mean
    data['temperature'] = data['temperature'].fillna(data['temperature'].mean())
    
    # Example: Convert to Celsius if not already
    # Assuming data is in Kelvin, convert to Celsius
    # data['temperature'] = data['temperature'] - 273.15 
    
    return data

def calculate_depth_profile(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates depth profile from pressure data.
    Assumes 'pressure' column exists and converts to depth in meters.
    """
    if 'pressure' not in data.columns:
        raise ValueError("DataFrame must contain a 'pressure' column.")
        
    # Example: Simple conversion from pressure (dbar) to depth (meters)
    # 1 dbar is approximately 1 meter of seawater depth
    data['depth_meters'] = data['pressure'] * 1.0048 # Conversion factor for seawater
    
    return data

def validate_sensor_readings(data: pd.DataFrame, min_temp: float = -2.0, max_temp: float = 30.0) -> pd.DataFrame:
    """
    Validates sensor readings for temperature and pressure against reasonable bounds.
    Adds 'is_valid_temp' and 'is_valid_pressure' boolean columns.
    """
    if 'temperature' not in data.columns or 'pressure' not in data.columns:
        raise ValueError("DataFrame must contain 'temperature' and 'pressure' columns.")
        
    data['is_valid_temp'] = (data['temperature'] >= min_temp) & (data['temperature'] <= max_temp)
    
    # Assuming pressure should be non-negative
    data['is_valid_pressure'] = data['pressure'] >= 0
    
    return data

if __name__ == "__main__":
    # Synthetic data for demonstration
    sample_data = pd.DataFrame({
        'timestamp': pd.to_datetime(['2025-01-01 10:00:00', '2025-01-01 10:01:00', '2025-01-01 10:02:00', '2025-01-01 10:03:00']),
        'temperature': [5.2, 5.3, np.nan, 5.1],
        'pressure': [10.5, 11.2, 12.0, 11.8],
        'salinity': [35.0, 35.1, 35.0, 35.2]
    })

    print("Original Data:")
    print(sample_data)

    # Process temperature data
    processed_temp_data = process_temperature_data(sample_data.copy())
    print("
Processed Temperature Data:")
    print(processed_temp_data)

    # Calculate depth profile
    depth_profile_data = calculate_depth_profile(processed_temp_data.copy())
    print("
Depth Profile Data:")
    print(depth_profile_data)

    # Validate sensor readings
    validated_data = validate_sensor_readings(depth_profile_data.copy())
    print("
Validated Sensor Readings:")
    print(validated_data)
