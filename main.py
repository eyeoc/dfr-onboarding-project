import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("can_data.csv")
print("Original shape: ", df.shape)

df = df.dropna() # remove missing values
df = df.reset_index(drop=True)
print("Cleaned shape: ", df.shape)

df["timestamp"] = pd.to_numeric(df["timestamp"], errors = "coerce")

analog1_mean = df["Analog Input #1"].mean()
analog2_mean = df["Analog Input #2"].mean()

print("Analog Input #1 mean:", analog1_mean)
print("Analog Input #2 mean:", analog2_mean)

# graph 1 — line plot
plt.figure()
plt.plot(df["timestamp"], df["Analog Input #1"])
plt.title("Analog Input #1 Over Time")
plt.xlabel("Timestamp")
plt.ylabel("Analog Input #1")
plt.savefig("analog1_line.png")

# graph 2 — scatter plot
plt.figure()
plt.scatter(df["Analog Input #1"], df["Analog Input #2"])
plt.title("Analog Input #1 vs Analog Input #2")
plt.xlabel("Analog Input #1")
plt.ylabel("Analog Input #2")
plt.savefig("analog_scatter.png")

print("Graphs saved.")