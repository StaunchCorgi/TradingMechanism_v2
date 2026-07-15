import pandas as pd
import os

def save_pois_to_csv(pois, filename="pois_log.csv"):
    """
    Saves POI dictionary list to CSV for tracking and analysis.
    """
    df = pd.DataFrame(pois)
    
    # Create folder if needed
    os.makedirs("logs", exist_ok=True)
    
    filepath = os.path.join("logs", filename)
    df.to_csv(filepath, index=False)
    print(f"[LOG] Saved {len(pois)} POIs to {filepath}")