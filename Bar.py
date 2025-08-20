import pandas as pd
import matplotlib.pyplot as plt

# UVCE Placement Data 2025
data = {
    'Branch': ['AIML', 'CSE', 'ECE', 'EEE', 'ISE', 'MECH', 'CIVIL'],
    'Placement %': [72.3, 91.9, 83.5, 84.0, 89.7, 84.2, 97.4]
}

# Create DataFrame
df = pd.DataFrame(data)

# Plot bar graph
plt.figure(figsize=(9,6))
bars = plt.bar(df['Branch'], df['Placement %'], color='teal')

# Add labels and title
plt.xlabel('Branch')
plt.ylabel('Placement Percentage (%)')
plt.title('UVCE Placement Statistics 2025 (Branch-wise)')
plt.ylim(60, 100) # y-axis limit for better visualization

# Add values on top of bars
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f'{bar.get_height():.1f}%', ha='center', va='bottom')

plt.show()
