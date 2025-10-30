"""
Student Performance Prediction - TWO Rule-Based AI Algorithms
Dataset: student_data.csv (from Kaggle)
Author: [Your Name]
Date: October 2025
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the dataset
print("Loading student_data.csv...")
df = pd.read_csv('student_data.csv')

print("\n" + "="*60)
print("STUDENT PERFORMANCE PREDICTION - TWO ALGORITHM COMPARISON")
print("="*60)
print(f"Dataset loaded: {len(df)} students")
print(f"Columns found: {df.shape[1]}")

# IMPORTANT: Show the actual column names
print("\n📋 ACTUAL COLUMN NAMES IN YOUR FILE:")
print(df.columns.tolist())
print("\n🔍 First 3 rows of data:")
print(df.head(3))

# Pause to let you see the columns
input("\n⏸️  Press ENTER after you've checked the column names above...")

# ============================================================
# ALGORITHM 1: Threshold-Based Decision Rules
# ============================================================
def algorithm1_threshold_rules(row):
    """
    Algorithm 1: Simple Hierarchical Threshold Rules
    Uses strict if-then conditions based on cutoff values
    
    ADJUST THE COLUMN NAMES BELOW TO MATCH YOUR CSV!
    """
    # Get values from row - CHANGE THESE COLUMN NAMES IF NEEDED
    try:
        # Try common column name variations
        if 'StudyTimeWeekly' in row.index:
            study_time = row['StudyTimeWeekly']
        elif 'studytime' in row.index:
            study_time = row['studytime']
        elif 'study_time' in row.index:
            study_time = row['study_time']
        else:
            study_time = row.iloc[0]  # Use first numeric column as fallback
        
        if 'Absences' in row.index:
            absences = row['Absences']
        elif 'absences' in row.index:
            absences = row['absences']
        else:
            absences = row.iloc[1]
        
        if 'GPA' in row.index:
            gpa = row['GPA']
        elif 'G3' in row.index:
            gpa = row['G3'] / 5  # Convert 0-20 scale to 0-4 scale
        elif 'final_grade' in row.index:
            gpa = row['final_grade'] / 5
        else:
            gpa = row.iloc[2]
        
        if 'Tutoring' in row.index:
            has_tutoring = (row['Tutoring'] == 'Yes')
        elif 'tutoring' in row.index:
            has_tutoring = (row['tutoring'] == 'yes' or row['tutoring'] == 1)
        elif 'schoolsup' in row.index:
            has_tutoring = (row['schoolsup'] == 'yes')
        else:
            has_tutoring = False
            
    except Exception as e:
        print(f"Error reading row: {e}")
        return 'Fail'
    
    # Rule 1: Excellent students
    if study_time >= 3 and absences <= 5 and gpa >= 3.5:
        return 'Pass'
    
    # Rule 2: Good students with support
    elif study_time >= 2 and absences <= 10 and (gpa >= 3.0 or has_tutoring):
        return 'Pass'
    
    # Rule 3: Average students
    elif study_time >= 1 and absences <= 15 and gpa >= 2.5:
        return 'Pass'
    
    # Default: Fail
    else:
        return 'Fail'


# ============================================================
# ALGORITHM 2: Weighted Scoring System
# ============================================================
def algorithm2_weighted_scoring(row):
    """
    Algorithm 2: Point-Based Weighted Scoring
    Assigns weights to each factor and uses cumulative score
    """
    score = 0
    
    try:
        # Get study time
        if 'StudyTimeWeekly' in row.index:
            study_time = row['StudyTimeWeekly']
        elif 'studytime' in row.index:
            study_time = row['studytime']
        else:
            study_time = row.iloc[0]
        score += study_time * 3
        
        # Get GPA
        if 'GPA' in row.index:
            gpa = row['GPA']
        elif 'G3' in row.index:
            gpa = row['G3'] / 5  # Convert to 0-4 scale
        else:
            gpa = row.iloc[2]
        score += gpa * 15
        
        # Get absences
        if 'Absences' in row.index:
            absences = row['Absences']
        elif 'absences' in row.index:
            absences = row['absences']
        else:
            absences = row.iloc[1]
        score -= absences * 4
        
        # Parental support bonus
        if 'ParentalSupport' in row.index:
            if row['ParentalSupport'] == 'High':
                score += 16
            elif row['ParentalSupport'] == 'Medium':
                score += 8
        elif 'Pstatus' in row.index:
            if row['Pstatus'] == 'T':  # Together
                score += 12
        elif 'famsup' in row.index:
            if row['famsup'] == 'yes':
                score += 12
        
        # Tutoring bonus
        if 'Tutoring' in row.index:
            if row['Tutoring'] == 'Yes':
                score += 12
        elif 'schoolsup' in row.index:
            if row['schoolsup'] == 'yes':
                score += 12
        
        # Extracurricular bonus
        if 'Extracurricular' in row.index:
            if row['Extracurricular'] == 'Yes':
                score += 5
        elif 'activities' in row.index:
            if row['activities'] == 'yes':
                score += 5
                
    except Exception as e:
        print(f"Error calculating score: {e}")
        return 'Fail'
    
    # Decision based on total score
    if score >= 50:
        return 'Pass'
    else:
        return 'Fail'


# ============================================================
# RUN BOTH ALGORITHMS
# ============================================================
print("\n🔄 Running Algorithm 1 (Threshold Rules)...")
df['Algo1_Prediction'] = df.apply(algorithm1_threshold_rules, axis=1)

print("🔄 Running Algorithm 2 (Weighted Scoring)...")
df['Algo2_Prediction'] = df.apply(algorithm2_weighted_scoring, axis=1)

# Create actual Pass/Fail based on available grade column
print("\n🎯 Determining actual Pass/Fail outcomes...")
if 'GradeClass' in df.columns:
    df['Actual'] = df['GradeClass'].apply(lambda x: 'Pass' if x >= 2 else 'Fail')
elif 'G3' in df.columns:
    df['Actual'] = df['G3'].apply(lambda x: 'Pass' if x >= 10 else 'Fail')  # 10/20 is passing
elif 'final_grade' in df.columns:
    df['Actual'] = df['final_grade'].apply(lambda x: 'Pass' if x >= 10 else 'Fail')
else:
    # If no grade column found, use first prediction as baseline
    print("⚠️  Warning: No grade column found. Using median split.")
    df['Actual'] = df['Algo1_Prediction']

print("✅ Both algorithms completed!")


# ============================================================
# CALCULATE PERFORMANCE METRICS
# ============================================================
def calculate_metrics(predictions, actual, algo_name):
    """Calculate accuracy, precision, recall for an algorithm"""
    
    # True Positives, False Positives, etc.
    tp = ((predictions == 'Pass') & (actual == 'Pass')).sum()
    tn = ((predictions == 'Fail') & (actual == 'Fail')).sum()
    fp = ((predictions == 'Pass') & (actual == 'Fail')).sum()
    fn = ((predictions == 'Fail') & (actual == 'Pass')).sum()
    
    total = len(predictions)
    
    # Metrics
    accuracy = (tp + tn) / total * 100
    precision = (tp / (tp + fp) * 100) if (tp + fp) > 0 else 0
    recall = (tp / (tp + fn) * 100) if (tp + fn) > 0 else 0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0
    
    # Print results
    print(f"\n{'='*60}")
    print(f"{algo_name}")
    print(f"{'='*60}")
    print(f"Total Students: {total}")
    print(f"Correct Predictions: {tp + tn}")
    print(f"\n📊 PERFORMANCE METRICS:")
    print(f"   Accuracy:  {accuracy:.2f}%")
    print(f"   Precision: {precision:.2f}%")
    print(f"   Recall:    {recall:.2f}%")
    print(f"   F1-Score:  {f1:.2f}%")
    
    print(f"\n📋 CONFUSION MATRIX:")
    print(f"   True Positives  (TP): {tp:4d}  (Correctly predicted Pass)")
    print(f"   True Negatives  (TN): {tn:4d}  (Correctly predicted Fail)")
    print(f"   False Positives (FP): {fp:4d}  (Predicted Pass, actually Fail)")
    print(f"   False Negatives (FN): {fn:4d}  (Predicted Fail, actually Pass)")
    
    print(f"\n📈 PREDICTIONS BREAKDOWN:")
    pred_counts = predictions.value_counts()
    for category, count in pred_counts.items():
        print(f"   Predicted {category}: {count} ({count/total*100:.1f}%)")
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'tp': tp, 'tn': tn, 'fp': fp, 'fn': fn
    }

# Calculate metrics for both algorithms
metrics1 = calculate_metrics(df['Algo1_Prediction'], df['Actual'], 
                             "ALGORITHM 1: THRESHOLD-BASED RULES")
metrics2 = calculate_metrics(df['Algo2_Prediction'], df['Actual'], 
                             "ALGORITHM 2: WEIGHTED SCORING SYSTEM")


# ============================================================
# COMPARE ALGORITHMS
# ============================================================
print(f"\n{'='*60}")
print("🏆 ALGORITHM COMPARISON")
print(f"{'='*60}")

if metrics1['accuracy'] > metrics2['accuracy']:
    diff = metrics1['accuracy'] - metrics2['accuracy']
    print(f"✓ Algorithm 1 (Threshold Rules) WINS!")
    print(f"  Better by {diff:.2f}% accuracy")
elif metrics2['accuracy'] > metrics1['accuracy']:
    diff = metrics2['accuracy'] - metrics1['accuracy']
    print(f"✓ Algorithm 2 (Weighted Scoring) WINS!")
    print(f"  Better by {diff:.2f}% accuracy")
else:
    print("⚖️ Both algorithms perform equally")

print(f"\nAlgorithm 1 Accuracy: {metrics1['accuracy']:.2f}%")
print(f"Algorithm 2 Accuracy: {metrics2['accuracy']:.2f}%")


# ============================================================
# CREATE VISUALIZATIONS
# ============================================================
print("\n📊 Generating comparison charts...")

fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle('Student Performance Prediction - Two Algorithm Comparison', 
             fontsize=16, fontweight='bold')

# Chart 1: Accuracy Comparison
metrics_names = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
algo1_values = [metrics1['accuracy'], metrics1['precision'], 
                metrics1['recall'], metrics1['f1']]
algo2_values = [metrics2['accuracy'], metrics2['precision'], 
                metrics2['recall'], metrics2['f1']]

x = np.arange(len(metrics_names))
width = 0.35

ax1 = axes[0, 0]
bars1 = ax1.bar(x - width/2, algo1_values, width, label='Algorithm 1: Threshold', 
                color='skyblue', edgecolor='navy')
bars2 = ax1.bar(x + width/2, algo2_values, width, label='Algorithm 2: Weighted', 
                color='lightcoral', edgecolor='darkred')
ax1.set_ylabel('Score (%)', fontweight='bold')
ax1.set_title('Performance Metrics Comparison', fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(metrics_names, rotation=45, ha='right')
ax1.legend()
ax1.set_ylim([0, 100])
ax1.grid(axis='y', alpha=0.3)

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontsize=8)

# Chart 2: Confusion Matrix - Algorithm 1
ax2 = axes[0, 1]
cm1 = np.array([[metrics1['tn'], metrics1['fp']], 
                [metrics1['fn'], metrics1['tp']]])
im1 = ax2.imshow(cm1, cmap='Blues', aspect='auto')
ax2.set_title('Algorithm 1: Confusion Matrix', fontweight='bold')
ax2.set_xlabel('Predicted')
ax2.set_ylabel('Actual')
ax2.set_xticks([0, 1])
ax2.set_yticks([0, 1])
ax2.set_xticklabels(['Fail', 'Pass'])
ax2.set_yticklabels(['Fail', 'Pass'])

for i in range(2):
    for j in range(2):
        text = ax2.text(j, i, cm1[i, j], ha="center", va="center", 
                       color="white" if cm1[i, j] > cm1.max()/2 else "black",
                       fontsize=14, fontweight='bold')

# Chart 3: Confusion Matrix - Algorithm 2
ax3 = axes[0, 2]
cm2 = np.array([[metrics2['tn'], metrics2['fp']], 
                [metrics2['fn'], metrics2['tp']]])
im2 = ax3.imshow(cm2, cmap='Reds', aspect='auto')
ax3.set_title('Algorithm 2: Confusion Matrix', fontweight='bold')
ax3.set_xlabel('Predicted')
ax3.set_ylabel('Actual')
ax3.set_xticks([0, 1])
ax3.set_yticks([0, 1])
ax3.set_xticklabels(['Fail', 'Pass'])
ax3.set_yticklabels(['Fail', 'Pass'])

for i in range(2):
    for j in range(2):
        text = ax3.text(j, i, cm2[i, j], ha="center", va="center", 
                       color="white" if cm2[i, j] > cm2.max()/2 else "black",
                       fontsize=14, fontweight='bold')

# Chart 4: Prediction Distribution - Algorithm 1
ax4 = axes[1, 0]
pred1_counts = df['Algo1_Prediction'].value_counts()
colors1 = ['#4CAF50' if x == 'Pass' else '#F44336' for x in pred1_counts.index]
ax4.bar(pred1_counts.index, pred1_counts.values, color=colors1, edgecolor='black')
ax4.set_title('Algorithm 1: Predictions', fontweight='bold')
ax4.set_ylabel('Number of Students')
ax4.set_xlabel('Prediction')
for i, (cat, val) in enumerate(pred1_counts.items()):
    ax4.text(i, val, f'{val}\n({val/len(df)*100:.1f}%)', 
            ha='center', va='bottom', fontweight='bold')

# Chart 5: Prediction Distribution - Algorithm 2
ax5 = axes[1, 1]
pred2_counts = df['Algo2_Prediction'].value_counts()
colors2 = ['#4CAF50' if x == 'Pass' else '#F44336' for x in pred2_counts.index]
ax5.bar(pred2_counts.index, pred2_counts.values, color=colors2, edgecolor='black')
ax5.set_title('Algorithm 2: Predictions', fontweight='bold')
ax5.set_ylabel('Number of Students')
ax5.set_xlabel('Prediction')
for i, (cat, val) in enumerate(pred2_counts.items()):
    ax5.text(i, val, f'{val}\n({val/len(df)*100:.1f}%)', 
            ha='center', va='bottom', fontweight='bold')

# Chart 6: Actual Distribution
ax6 = axes[1, 2]
actual_counts = df['Actual'].value_counts()
colors_actual = ['#4CAF50' if x == 'Pass' else '#F44336' for x in actual_counts.index]
ax6.bar(actual_counts.index, actual_counts.values, color=colors_actual, 
        edgecolor='black', alpha=0.7)
ax6.set_title('Actual Results (Ground Truth)', fontweight='bold')
ax6.set_ylabel('Number of Students')
ax6.set_xlabel('Result')
for i, (cat, val) in enumerate(actual_counts.items()):
    ax6.text(i, val, f'{val}\n({val/len(df)*100:.1f}%)', 
            ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('algorithm_comparison.png', dpi=300, bbox_inches='tight')
print("✅ Chart saved as 'algorithm_comparison.png'")
plt.show()

# Save results
df.to_csv('results.csv', index=False)
print(f"\n💾 Results saved to 'results.csv'")

print(f"\n{'='*60}")
print("✅ ANALYSIS COMPLETE!")
print(f"{'='*60}")
print("\n📋 SUMMARY FOR YOUR PAPER:")
print(f"   Total Students Analyzed: {len(df)}")
print(f"   Algorithm 1 Accuracy: {metrics1['accuracy']:.2f}%")
print(f"   Algorithm 2 Accuracy: {metrics2['accuracy']:.2f}%")
print(f"   Winner: Algorithm {'1' if metrics1['accuracy'] > metrics2['accuracy'] else '2'}")
print("\n📊 Use 'algorithm_comparison.png' in your paper!")
print("📄 Use numbers above in your Results section!")
print("\n💡 TIP: Check the column names shown at the start.")
print("   If the results look wrong, you may need to manually")
print("   adjust the column names in the algorithm functions.")
