import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Global variable dictionary simulating selection of different mission assets
MISSIONS_DB = {
    "aqua-modis": {"name": "Sea Surface Temperature (SST)", "unit": "°C", "data": [21.2, 21.4, 21.5, 21.9, 22.3, 22.6]},
    "grace-fo": {"name": "Ice Sheet Mass Anomaly", "unit": "Gt", "data": [0.0, -120.4, -240.8, -390.1, -510.5, -670.2]},
    "oco-2": {"name": "Atmospheric Column CO2", "unit": "ppm", "data": [412.5, 415.1, 417.8, 420.2, 422.6, 425.1]}
}

def analyze_trends(years, values):
    """
    Computes slope (How Much) and p-value (Scientific Significance).
    Scientists call a change 'significant' if p-value < 0.05 (95% confidence).
    """
    slope, intercept, r_value, p_value, std_err = linregress(years, values)
    is_significant = p_value < 0.05
    return slope, intercept, p_value, is_significant

def display_dashboard(mission_id, region, years, values):
    slope, intercept, p_value, is_sig = analyze_trends(years, values)
    meta = MISSIONS_DB[mission_id]
    
    print(f"\n=======================================================")
    print(f"🌍 EARTH SCIENCE METRICS ANALYZER - APEX HORIZON")
    print(f"=======================================================")
    print(f" [WHAT]  Variable   : {meta['name']}")
    print(f" [WHERE] Region     : {region}")
    print(f" [WHEN]  Time Range : {years[0]} to {years[-1]}")
    print(f"-------------------------------------------------------")
    print(f" 📈 [HOW MUCH] Trend Rate : {slope:+.4f} {meta['unit']}/year")
    print(f" 🔬 [SIGNIFICANCE] P-Value: {p_value:.4f}")
    print(f" 📢 [DECISION] Status     : {'🔴 SCIENTIFICALLY SIGNIFICANT CHANGE' if is_sig else '⚪ NOT STATISTICALLY SIGNIFICANT'}")
    print(f"=======================================================\n")
    return slope, intercept

def main():
    # Baseline active configuration
    current_mission = "aqua-modis"
    current_region = "North Atlantic Anomalous Zone (Grid: 45N, 30W)"
    years = np.array([2020, 2021, 2022, 2023, 2024, 2025])
    
    print("Launching Earth System Science Analytics Dashboard...")
    
    while True:
        try:
            cmd = input("earth-engine $ ").strip().lower()
            if not cmd: continue
            
            if cmd == "exit":
                print("Shutting down core telemetry. System safe.")
                break
                
            elif cmd == "select":
                print("\nAvailable Mission Variables:")
                for k, v in MISSIONS_DB.items():
                    print(f"  {k:12} -> {v['name']}")
                choice = input("Enter mission ID: ").strip()
                if choice in MISSIONS_DB:
                    current_mission = choice
                    print(f"[SUCCESS] Switched variable targeting context to: {MISSIONS_DB[choice]['name']}")
                else:
                    print("[ERROR] Mission vector invalid.")
                    
            elif cmd == "where":
                new_region = input("Specify target coordinates/region profile: ").strip()
                if new_region:
                    current_region = new_region
                    print(f"[SUCCESS] Spatial target localized to: {current_region}")
                    
            elif cmd == "status":
                values = np.array(MISSIONS_DB[current_mission]["data"])
                display_dashboard(current_mission, current_region, years, values)
                
            elif cmd == "plot":
                values = np.array(MISSIONS_DB[current_mission]["data"])
                meta = MISSIONS_DB[current_mission]
                slope, intercept, p_value, is_sig = analyze_trends(years, values)
                
                plt.figure(figsize=(9, 5))
                plt.scatter(years, values, color='darkorange', s=100, label='Observations')
                plt.plot(years, slope * years + intercept, color='navy', linestyle='-', linewidth=2, 
                         label=f"Trend ({slope:+.3f} {meta['unit']}/yr)")
                
                sig_text = "Significant (p < 0.05)" if is_sig else "Not Significant"
                plt.title(f"{meta['name']} Change Over Time\nLocation: {current_region} [{sig_text}]")
                plt.xlabel("Timeline (Years)")
                plt.ylabel(f"Measured Delta ({meta['unit']})")
                plt.grid(True, linestyle=':')
                plt.legend()
                
                fn = f"{current_mission}_analysis.png"
                plt.savefig(fn, dpi=300, bbox_inches='tight')
                plt.close()
                print(f"[SUCCESS] Visual evidence matrix rendered cleanly to: '{fn}'\n")
                
            else:
                print("Valid instructions: select | where | status | plot | exit")
                
        except KeyboardInterrupt:
            print("\n[ALERT] System Interrupted. Use 'exit' to safe-close.")
        except Exception as e:
            print(f"[CRITICAL ERROR] Core analytical fault: {e}")

if __name__ == "__main__":
    main()