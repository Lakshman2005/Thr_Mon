import matplotlib.pyplot as plt
import numpy as np
import os
import seaborn as sns

# Create directory if it doesn't exist
output_dir = "review_paper"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Set style
plt.style.use('ggplot')
sns.set_theme(style="whitegrid")

# 1. Bar Chart: NLP Model Accuracy Comparison
models = ['Naïve Bayes', 'SVM', 'LSTM', 'BERT', 'Proposed Hybrid']
accuracy = [82.5, 85.4, 89.2, 93.5, 96.8]

plt.figure(figsize=(10, 6))
bars = plt.bar(models, accuracy, color=['#95a5a6', '#f1c40f', '#3498db', '#9b59b6', '#2ecc71'])
plt.xlabel('NLP Models', fontsize=12)
plt.ylabel('Accuracy (%)', fontsize=12)
plt.title('Performance Comparison of NLP Models', fontsize=14)
plt.ylim(80, 100)
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height}%', ha='center', va='bottom')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'accuracy_comparison.png'), dpi=300)
plt.close()

# 2. Pie Chart: Threat Distribution
threats = ['Phishing', 'Ransomware', 'Data Leak', 'DDoS', 'Zero-Day']
sizes = [35, 25, 20, 12, 8]
colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0']

plt.figure(figsize=(7, 7))
plt.pie(sizes, labels=threats, colors=colors, autopct='%1.1f%%', startangle=140, explode=(0.05, 0.05, 0, 0, 0))
plt.title('Distribution of Detected Threats via OSINT', fontsize=14)
plt.axis('equal')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'threat_distribution.png'), dpi=300)
plt.close()

# 3. Line Plot: System Latency vs Data Volume
tweets_per_sec = [100, 500, 1000, 2000, 5000, 10000]
latency_ms = [15, 22, 35, 58, 110, 240] 

plt.figure(figsize=(10, 6))
plt.plot(tweets_per_sec, latency_ms, marker='o', linestyle='-', color='#e74c3c', linewidth=2.5)
plt.fill_between(tweets_per_sec, latency_ms, color='#e74c3c', alpha=0.1)
plt.xlabel('Input Volume (Tweets/sec)', fontsize=12)
plt.ylabel('Processing Latency (ms)', fontsize=12)
plt.title('Real-Time System Scalability Analysis', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'latency_analysis.png'), dpi=300)
plt.close()

# 4. Confusion Matrix (Synthetic)
# Categories: Legitimate, Phishing, Ransomware, DDoS
confusion_matrix = np.array([
    [980, 12, 5, 3],    # Legitimate
    [15, 945, 25, 15],  # Phishing
    [8, 10, 960, 22],   # Ransomware
    [5, 8, 12, 975]     # DDoS
])
categories = ['Legitimate', 'Phishing', 'Ransomware', 'DDoS']

plt.figure(figsize=(8, 7))
sns.heatmap(confusion_matrix, annot=True, fmt='d', cmap='Blues', 
            xticklabels=categories, yticklabels=categories)
plt.xlabel('Predicted Label', fontsize=12)
plt.ylabel('True Label', fontsize=12)
plt.title('Confusion Matrix of Threat Classification', fontsize=14)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'confusion_matrix.png'), dpi=300)
plt.close()

# 5. Figure 1: Limitations of Traditional Cybersecurity Mechanisms
labels = ['Signature Updates\n(Slow)', 'Data Scalability\n(Low)', 'False Alarms\n(High)', 'Zero-Day Detection\n(Minimal)', 'Human Error\n(Frequent)']
scores = [85, 90, 75, 95, 80] # Degree of limitation/impact

plt.figure(figsize=(10, 6))
# Use a horizontal bar chart for a clean "pro/con" or "limitation" look
colors = sns.color_palette("muted", 5)
plt.barh(labels, scores, color=colors)
plt.xlabel('Impact/Severity Score', fontsize=12)
plt.title('Fig 1. Limitations of Traditional Cybersecurity Mechanisms', fontsize=14)
plt.xlim(0, 100)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'limitations_traditional.png'), dpi=300)
plt.close()

# 6. Figure 2: Role of CTI in Incident Response
# We'll create a "circular" or "flow" representation of the IR phases
phases = ['Preparation', 'Identification', 'Containment', 'Eradication', 'Recovery', 'Lessons Learned']
cti_contribution = [95, 98, 85, 80, 75, 90] # Percentage contribution of CTI

plt.figure(figsize=(10, 6))
# Radar chart style using polar coordinates
angles = np.linspace(0, 2 * np.pi, len(phases), endpoint=False).tolist()
cti_contribution += cti_contribution[:1]
angles += angles[:1]

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
ax.fill(angles, cti_contribution, color='#3498db', alpha=0.25)
ax.plot(angles, cti_contribution, color='#3498db', linewidth=2)
ax.set_yticklabels([])
ax.set_xticks(angles[:-1])
ax.set_xticklabels(phases, fontsize=12)
plt.title('Fig 2. Role of Intelligent CTI in Supporting Real-Time incident Response', fontsize=14, pad=20)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'role_of_cti.png'), dpi=300)
plt.close()

print("Graphs generated successfully including Fig 1 and Fig 2.")
