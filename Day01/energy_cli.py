"""Energy CLI v1 — classifies an electricity price and computes total cost.

Reads price ($/MWh) and usage (kWh) from stdin, validates inputs,
classifies the price, and prints a formatted receipt.

Exit codes:
    0 — success
    1 — invalid input (out of plausible range)
"""


print("Welcome to Energy CLI v1")
print("="*30)


print("Enter electricity price ($/MWh):", end=" ")
price=float(input())

if price < -1000 or price > 10000:
    print(f"price ${price} is outside plausible range [-1000, 10000]")
    exit(1)

print("Enter electricity usage (kWh):", end=" ")
usage=float(input())

if usage < 0 or usage > 1_000_000:
    print(f"usage {usage} kWh is outside plausible range [0, 1,000,000]")
    exit(1)

if price < 0:
    classification = "Negative"
elif 0 <= price < 30:
    classification = "Low"
elif 30 <= price < 100:
    classification = "Normal"
elif 100 <= price < 300:
   classification = "High"
else:
    classification = "Extreme"
    
print()
print("="*30)   
print("Energy Usage Receipt")
print("="*30)
print(f"Price:          ${price:.2f}/MWh")
print(f"Classification: {classification}")
print(f"Usage:          {usage} kWh")
print(f"Total Cost:     ${price*usage/1000:.2f}")
print("="*30)







