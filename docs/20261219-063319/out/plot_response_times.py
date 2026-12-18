import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv
import os

base = os.path.expanduser('~/ws/out')
csv_path = os.path.join(base, 'response_times.csv')
png_path = os.path.join(base, 'response_times.png')

urls = []
times = []

with open(csv_path, 'r') as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) >= 3:
            urls.append(row[0])
            times.append(float(row[2]))

plt.figure(figsize=(8, 5))
plt.bar(urls, times, color='skyblue', edgecolor='navy')
plt.ylabel('Response Time (seconds)')
plt.title('Website Response Time Comparison')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig(png_path, dpi=150)
print("Graph saved to", png_path)