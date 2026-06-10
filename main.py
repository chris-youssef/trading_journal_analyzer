import pandas as pd 

df = pd.read_csv("data/trades.csv")

#win rate
num_wins = len(df[df["result"] == "Win"])
win_rate = num_wins / len(df) * 100
print(f"Win rate: {win_rate:.2f}%")

#Average R
r_multiple_average = df["r_multiple"].mean()
print(f"Average R-multiple: {r_multiple_average:.2f}")

#Total R
total_r_multiple = df["r_multiple"].sum()
print(f"Total R-multiple: {total_r_multiple:.2f}")

#Total trades win/loss
total_trades = len(df)
print(f"Total number of trades taken: {total_trades}")

print(f"Total number of wins: {num_wins}")
print(f"Total number of losses: {total_trades - num_wins}")

#Best trade
sorted_df = df.sort_values(["r_multiple"], ascending=False)
print("Most profitable trade: \n")
print(sorted_df.head(1))

#Worst Trade
print("Worst trade: \n")
print(sorted_df.tail(1))

#Average R by ticker
average_r_by_ticker = df.groupby("ticker")["r_multiple"].mean()
print()
print("Average R by ticker: ")
print("Ticker     Average R")
print("---------------------")

for ticker, avg_r in average_r_by_ticker.items():
    print(f"{ticker:<10} {avg_r:.2f}")

#Average r by strategy
average_r_by_strategy = df.groupby("strategy")["r_multiple"].mean()
print()
print("Average R by strategy: ")
print("Strategy     Average R")
print("---------------------")

for strategy, avg_r in average_r_by_strategy.items():
    print(f"{strategy:<10} {avg_r:.2f}")

#Best strategy by average R
best_strategy = average_r_by_strategy.idxmax()
best_strategy_r = average_r_by_strategy[best_strategy]

print()
print("Best Strategy by Average R:")
print(f"{best_strategy}: {best_strategy_r:.2f}R")

#Best ticker by average R
# Best ticker by average R
best_ticker = average_r_by_ticker.idxmax()
best_ticker_r = average_r_by_ticker[best_ticker]

print()
print("Best Ticker by Average R:")
print(f"{best_ticker}: {best_ticker_r:.2f}R")

#Win rate by ticker
num_wins_per_ticker = df[df["result"] == "Win"].groupby("ticker").size()
total_trades_per_ticker = df.groupby("ticker").size()

win_rate_by_ticker = (num_wins_per_ticker / total_trades_per_ticker * 100)

print()
print("Win Rate by Ticker:")
print("Ticker     Win Rate")
print("-------------------")

for ticker, win_rate in win_rate_by_ticker.items():
    print(f"{ticker:<10} {win_rate:.2f}%")






