import pandas as pd
import matplotlib.pyplot as plt

# UVCE Placement Data 2025
data = {
    'Branch': ['AIML', 'CSE', 'ECE', 'EEE', 'ISE', 'MECH', 'CIVIL'],
    'Placement %': [72.3, 91.9, 83.5, 84.0, 89.7, 84.2, 97.4]
}

# Create DataFrame
df = pd.DataFrame(data)

# Plot dot graph
plt.figure(figsize=(9,6))
plt.scatter(df['Branch'], df['Placement %'], color='darkred', s=120, marker='o')

# Add labels and title
plt.xlabel('Branch')
plt.ylabel('Placement Percentage (%)')
plt.title('UVCE Placement Statistics 2025 (Branch-wise)')
plt.ylim(60, 100)

# Add values above dots
for i, val in enumerate(df['Placement %']):
    plt.text(i, val + 0.8, f'{val:.1f}%', ha='center', fontsize=10)

plt.grid(axis='y', linestyle='--', alpha=0.7) # optional grid
plt.show()
