# Smart Farmer AI - Simple Version

print("Welcome to Smart Farmer AI")

# User inputs
rainfall = float(input("Enter rainfall (mm): "))
temperature = float(input("Enter temperature (°C): "))

# Simple logic
if rainfall < 500:
    print("Low rainfall detected. Consider irrigation.")
else:
    print("Rainfall is sufficient.")

if temperature > 35:
    print("High temperature. Crop stress possible.")
else:
    print("Temperature is normal.")

print("Prediction system running successfully 🚀")
