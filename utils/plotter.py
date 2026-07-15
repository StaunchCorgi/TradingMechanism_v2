import matplotlib.pyplot as plt

def plot_pois(prices, pois):
    plt.figure(figsize=(12,6))
    plt.plot(prices.index, prices['close'], label="Price", color="black")

    for poi in pois:
        color = 'green' if poi['zone_type'] == 'demand' else 'red'
        plt.axhline(poi['origin_price'], color=color, linestyle='--', alpha=0.6)
        plt.text(poi['origin_time'], poi['origin_price'], poi['zone_type'], color=color)

    plt.title("Price with POI Zones")
    plt.legend()
    plt.show()