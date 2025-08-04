import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sample_ticket.csv")

# Basic info
print("\n Category distribution:\n", df['category'].value_counts())
print("\n Theme distribution:\n", df['theme'].value_counts())

# Plot 1: Ticket Category Distribution
plt.figure(figsize=(8, 4))
sns.countplot(data=df, x='category', order=df['category'].value_counts().index)
plt.title("Ticket Category Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Plot 2: Theme Distribution
plt.figure(figsize=(8, 4))
sns.countplot(data=df, x='theme', order=df['theme'].value_counts().index)
plt.title("Theme Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Plot 3: Ticket Length Distribution
df['text'] = df['title'] + " " + df['description']
df['text_length'] = df['text'].apply(lambda x: len(x.split()))
plt.figure(figsize=(8, 4))
sns.histplot(df['text_length'], bins=30, kde=True)
plt.title("Distribution of Ticket Text Lengths")
plt.xlabel("Word Count")
plt.tight_layout()
plt.show()
