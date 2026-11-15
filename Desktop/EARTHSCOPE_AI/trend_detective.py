import sys
import numpy as np
import matplotlib.pyplot as plt

def calculate_trend(years, temperature):
    slope, intercept = np.polyfit(years, temperature, 1)
    return slope, intercept

def show_help():
    print("\n=== Trend Detective: Command Mode ===")
    print("  status    - Check current dataset and trend slope")
    print("  plot      - Generate and save the trend analysis graph")
    print("  forecast  - Predict future temperatures (next 5 years)")
    print("  help      - Display this command manual")
    print("  exit      - Terminate the script cleanly")
    print("=====================================\n")

def main():
    # Initial Core Dataset
    years = np.array([2020, 2021, 2022, 2023, 2024, 2025])
    temperature = np.array([25.1, 25.4, 25.8, 26.0, 26.5, 26.9])
    
    print("Initializing Trend Detective Command Mode...")
    show_help()
    
    while True:
        try:
            # Persistent interactive command loop
            cmd = input("detective-mode $ ").strip().lower()
            
            if not cmd:
                continue
                
            if cmd == "exit":
                print("Exiting Command Mode. Goodbye!")
                break
                
            elif cmd == "help":
                show_help()
                
            elif cmd == "status":
                slope, _ = calculate_trend(years, temperature)
                print(f"\n[STATUS] Data points: {len(years)} years tracked (2020-2025)")
                print(f"[STATUS] Current Slope: {slope:.4f}°C/year")
                print(f"[STATUS] Climate Signal: {'Temperature is increasing' if slope > 0 else 'Stable/Decreasing'}\n")
                
            elif cmd == "plot":
                print("Generating fresh visualization...")
                slope, intercept = calculate_trend(years, temperature)
                plt.figure(figsize=(8, 5))
                plt.scatter(years, temperature, color='red', label='Actual Records')
                plt.plot(years, slope * years + intercept, color='blue', linestyle='--', label='Regression Line')
                plt.title('Temperature Trend Analysis - Apex Horizon')
                plt.xlabel('Year')
                plt.ylabel('Temperature (°C)')
                plt.legend()
                plt.grid(True)
                
                output_file = 'temperature_trend.png'
                plt.savefig(output_file, dpi=300)
                plt.close()
                print(f"[SUCCESS] Plot compiled and exported safely to '{output_file}'\n")
                
            elif cmd == "forecast":
                slope, intercept = calculate_trend(years, temperature)
                future_years = np.array([2026, 2027, 2028, 2029, 2030])
                predictions = slope * future_years + intercept
                print("\n=== 5-Year Predictive Forecast ===")
                for y, p in zip(future_years, predictions):
                    print(f"  Year {y}: {p:.2f}°C (Estimated)")
                print("==================================\n")
                
            else:
                print(f"[ERROR] Unknown instruction '{cmd}'. Type 'help' for valid options.")
                
        except KeyboardInterrupt:
            print("\n[SYSTEM] KeyboardInterrupt caught. Use 'exit' to quit safely.")
        except Exception as e:
            print(f"[ALERT] Execution failure: {e}")

if __name__ == "__main__":
    main()