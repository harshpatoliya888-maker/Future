"""
liquid_future_simulation.py

Simulate a liquid futures market reacting to its underlying stock.
If the stock moves +1%, the future moves +0.8% (liquidity dampens movement).

How to run:
    pip install matplotlib pandas numpy
    python liquid_future_simulation.py
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Parameters
# -------------------------------
np.random.seed(42)
initial_stock_price = 100.0
initial_future_price = 100.5  # small basis
future_reaction_factor = 0.8  # reacts 80% of stock change
num_days = 60  # simulation length

# -------------------------------
# Simulation
# -------------------------------
stock_prices = [initial_stock_price]
future_prices = [initial_future_price]

for i in range(1, num_days + 1):
    # Random daily change between -1.5% and +1.5%
    stock_return = np.random.uniform(-0.015, 0.015)
    stock_new = stock_prices[-1] * (1 + stock_return)
    stock_prices.append(stock_new)

    # Future reacts to 80% of stock move
    future_return = stock_return * future_reaction_factor
    future_new = future_prices[-1] * (1 + future_return)
    future_prices.append(future_new)

# -------------------------------
# Create DataFrame
# -------------------------------
df = pd.DataFrame({
    "Day": range(len(stock_prices)),
    "Stock Price": stock_prices,
    "Future Price": future_prices
})

# -------------------------------
# Plot
# -------------------------------
plt.figure(figsize=(10, 6))
plt.plot(df["Day"], df["Stock Price"], label="Spot (Underlying)", linewidth=2)
plt.plot(df["Day"], df["Future Price"], label="Future (0.8x Reaction)", linewidth=2, linestyle="--")
plt.title("Liquid Futures vs Underlying Price Reaction")
plt.xlabel("Days")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.show()

# -------------------------------
# Display correlation
# -------------------------------
corr = df["Stock Price"].pct_change().corr(df["Future Price"].pct_change())
print(f"Correlation between stock and future returns: {corr:.2f}")
