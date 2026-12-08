"""Compare a prediction file with the reference labels."""

import argparse
from pathlib import Path

import numpy as np
# from sklearn.metrics import (
#     accuracy_score, 
#     precision_score, 
#     recall_score, 
#     f1_score,
#     confusion_matrix,
#     classification_report
# )

# def load_labels(file_path):
#     """Load labels from a file (one label per line)"""
#     labels = []
#     with open(file_path, 'r', encoding='utf-8') as f:
#         for line in f:
#             line = line.strip()
#             if line:  # Skip empty lines
#                 try:
#                     labels.append(int(line))
#                 except ValueError:
#                     print(f"Warning: Invalid label '{line}' in {file_path}")
#                     labels.append(-1)  # Mark invalid
#     return labels

# def compare_label_files(pred_file, true_file, output_mismatch_file):
#     """
#     Compare predicted labels with true labels
#     Returns metrics and writes mismatches to file
#     """
#     # Load both files
#     print(f"Loading predictions from: {pred_file}")
#     print(f"Loading true labels from: {true_file}")

#     pred_labels = load_labels(pred_file)
#     true_labels = load_labels(true_file)

#     # Check if lengths match
#     if len(pred_labels) != len(true_labels):
#         print(f"\n⚠️  WARNING: File lengths don't match!")
#         print(f"   Predictions: {len(pred_labels)} lines")
#         print(f"   True labels: {len(true_labels)} lines")

#         # Truncate to shorter length
#         min_len = min(len(pred_labels), len(true_labels))
#         pred_labels = pred_labels[:min_len]
#         true_labels = true_labels[:min_len]
#         print(f"   Truncated to: {min_len} lines")

#     # Find mismatches
#     mismatches = []
#     correct = 0
#     mismatch_indices = []

#     for i, (pred, true) in enumerate(zip(pred_labels, true_labels)):
#         if pred == true:
#             correct += 1
#         else:
#             mismatches.append({
#                 'line': i + 1,  # 1-indexed for readability
#                 'predicted': pred,
#                 'true': true
#             })
#             mismatch_indices.append(i)

#     # Calculate metrics
#     accuracy = correct / len(pred_labels) if len(pred_labels) > 0 else 0

#     # Get unique labels present
#     unique_labels = sorted(set(true_labels + pred_labels))
#     # Filter out -1 (invalid) if present
#     unique_labels = [l for l in unique_labels if l >= 0]

#     # Calculate metrics for each class and macro/micro averages
#     # Note: Some metrics may have warnings if a class is missing
#     try:
#         precision_macro = precision_score(true_labels, pred_labels, average='macro', zero_division=0)
#         recall_macro = recall_score(true_labels, pred_labels, average='macro', zero_division=0)
#         f1_macro = f1_score(true_labels, pred_labels, average='macro', zero_division=0)

#         precision_micro = precision_score(true_labels, pred_labels, average='micro', zero_division=0)
#         recall_micro = recall_score(true_labels, pred_labels, average='micro', zero_division=0)
#         f1_micro = f1_score(true_labels, pred_labels, average='micro', zero_division=0)

#         precision_weighted = precision_score(true_labels, pred_labels, average='weighted', zero_division=0)
#         recall_weighted = recall_score(true_labels, pred_labels, average='weighted', zero_division=0)
#         f1_weighted = f1_score(true_labels, pred_labels, average='weighted', zero_division=0)

#         # Per-class metrics
#         class_report = classification_report(true_labels, pred_labels, 
#                                             labels=[0, 1, 2],
#                                             target_names=['Negative (0)', 'Neutral (1)', 'Positive (2)'],
#                                             zero_division=0,
#                                             output_dict=True)

#         # Confusion matrix
#         cm = confusion_matrix(true_labels, pred_labels, labels=[0, 1, 2])

#     except Exception as e:
#         print(f"Warning: Could not calculate all metrics: {e}")
#         precision_macro = recall_macro = f1_macro = 0
#         precision_micro = recall_micro = f1_micro = 0
#         precision_weighted = recall_weighted = f1_weighted = 0
#         cm = np.zeros((3, 3))
#         class_report = {}

#     # Write mismatches to file
#     with open(output_mismatch_file, 'w', encoding='utf-8') as f:
#         f.write("="*80 + "\n")
#         f.write("MISMATCH REPORT - Predicted vs True Labels\n")
#         f.write("="*80 + "\n\n")
#         f.write(f"Total lines compared: {len(pred_labels)}\n")
#         f.write(f"Correct predictions: {correct}\n")
#         f.write(f"Incorrect predictions: {len(mismatches)}\n")
#         f.write(f"Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)\n\n")

#         f.write("-"*80 + "\n")
#         f.write("DETAILED MISMATCHES (Line by Line)\n")
#         f.write("-"*80 + "\n\n")

#         if mismatches:
#             f.write(f"{'Line #':<8} {'Predicted':<12} {'True Label':<12} {'Status'}\n")
#             f.write("-"*50 + "\n")
#             for m in mismatches:
#                 # Determine status description
#                 if m['predicted'] == 0 and m['true'] == 2:
#                     status = "Predicted Negative, Actually Positive (Extreme Error)"
#                 elif m['predicted'] == 2 and m['true'] == 0:
#                     status = "Predicted Positive, Actually Negative (Extreme Error)"
#                 elif m['predicted'] == 0 and m['true'] == 1:
#                     status = "Predicted Negative, Actually Neutral"
#                 elif m['predicted'] == 1 and m['true'] == 0:
#                     status = "Predicted Neutral, Actually Negative"
#                 elif m['predicted'] == 1 and m['true'] == 2:
#                     status = "Predicted Neutral, Actually Positive"
#                 elif m['predicted'] == 2 and m['true'] == 1:
#                     status = "Predicted Positive, Actually Neutral"
#                 else:
#                     status = "Mismatch"

#                 f.write(f"{m['line']:<8} {m['predicted']:<12} {m['true']:<12} {status}\n")
#         else:
#             f.write("No mismatches found! All predictions are correct.\n")

#     # Print results to console
#     print("\n" + "="*70)
#     print("CLASSIFICATION RESULTS")
#     print("="*70)

#     print(f"\n📊 BASIC STATISTICS:")
#     print(f"   Total samples: {len(pred_labels)}")
#     print(f"   Correct: {correct}")
#     print(f"   Incorrect: {len(mismatches)}")
#     print(f"   Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")

#     print(f"\n📈 MACRO AVERAGE (unweighted mean across classes):")
#     print(f"   Precision: {precision_macro:.4f}")
#     print(f"   Recall: {recall_macro:.4f}")
#     print(f"   F1-Score: {f1_macro:.4f}")

#     print(f"\n📊 MICRO AVERAGE (global average):")
#     print(f"   Precision: {precision_micro:.4f}")
#     print(f"   Recall: {recall_micro:.4f}")
#     print(f"   F1-Score: {f1_micro:.4f}")

#     print(f"\n⚖️  WEIGHTED AVERAGE (weighted by class support):")
#     print(f"   Precision: {precision_weighted:.4f}")
#     print(f"   Recall: {recall_weighted:.4f}")
#     print(f"   F1-Score: {f1_weighted:.4f}")

#     # Confusion Matrix
#     print(f"\n📊 CONFUSION MATRIX:")
#     print(f"   (Rows: True Labels, Columns: Predicted Labels)")
#     print(f"   {'':>12} {'Neg (0)':<10} {'Neu (1)':<10} {'Pos (2)':<10}")
#     print(f"   {'-'*42}")
#     for i, label_name in enumerate(['Neg (0)', 'Neu (1)', 'Pos (2)']):
#         print(f"   {label_name:<10} {cm[i][0]:<10} {cm[i][1]:<10} {cm[i][2]:<10}")

#     # Per-class metrics
#     print(f"\n📊 PER-CLASS METRICS:")
#     print(f"   {'Class':<12} {'Precision':<12} {'Recall':<12} {'F1-Score':<12} {'Support':<10}")
#     print(f"   {'-'*60}")
#     for class_name in ['0', '1', '2']:
#         if class_name in class_report:
#             metrics = class_report[class_name]
#             label_text = ['Negative', 'Neutral', 'Positive'][int(class_name)]
#             print(f"   {label_text:<12} {metrics['precision']:<12.4f} {metrics['recall']:<12.4f} {metrics['f1-score']:<12.4f} {metrics['support']:<10.0f}")

#     print(f"\n💾 Mismatches saved to: {output_mismatch_file}")
#     print("="*70)

#     return {
#         'accuracy': accuracy,
#         'precision_macro': precision_macro,
#         'recall_macro': recall_macro,
#         'f1_macro': f1_macro,
#         'precision_micro': precision_micro,
#         'recall_micro': recall_micro,
#         'f1_micro': f1_micro,
#         'precision_weighted': precision_weighted,
#         'recall_weighted': recall_weighted,
#         'f1_weighted': f1_weighted,
#         'confusion_matrix': cm,
#         'total_samples': len(pred_labels),
#         'correct': correct,
#         'incorrect': len(mismatches),
#         'mismatch_indices': mismatch_indices
#     }

# def compare_with_tweet_text(pred_file, true_file, tweet_file, output_mismatch_file):
#     """
#     Compare labels and also show the actual tweet text for mismatches
#     """
#     # Load all files
#     pred_labels = load_labels(pred_file)
#     true_labels = load_labels(true_file)

#     # Load tweets
#     tweets = []
#     with open(tweet_file, 'r', encoding='utf-8') as f:
#         for line in f:
#             tweets.append(line.strip())

#     # Ensure lengths match
#     min_len = min(len(pred_labels), len(true_labels), len(tweets))
#     pred_labels = pred_labels[:min_len]
#     true_labels = true_labels[:min_len]
#     tweets = tweets[:min_len]

#     # Find mismatches
#     mismatches = []
#     correct = 0

#     for i, (pred, true) in enumerate(zip(pred_labels, true_labels)):
#         if pred == true:
#             correct += 1
#         else:
#             mismatches.append({
#                 'line': i + 1,
#                 'tweet': tweets[i],
#                 'predicted': pred,
#                 'true': true
#             })

#     # Calculate accuracy
#     accuracy = correct / len(pred_labels) if len(pred_labels) > 0 else 0

#     # Write detailed mismatch report with tweets
#     with open(output_mismatch_file, 'w', encoding='utf-8') as f:
#         f.write("="*100 + "\n")
#         f.write("DETAILED MISMATCH REPORT - With Tweet Text\n")
#         f.write("="*100 + "\n\n")
#         f.write(f"Total samples: {len(pred_labels)}\n")
#         f.write(f"Correct: {correct}\n")
#         f.write(f"Incorrect: {len(mismatches)}\n")
#         f.write(f"Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)\n\n")

#         f.write("-"*100 + "\n")
#         f.write("MISMATCHED PREDICTIONS (with original tweets)\n")
#         f.write("-"*100 + "\n\n")

#         for m in mismatches:
#             f.write(f"\n{'='*100}\n")
#             f.write(f"Line {m['line']}\n")
#             f.write(f"Tweet: {m['tweet']}\n")
#             f.write(f"Predicted: {m['predicted']} ({['Negative', 'Neutral', 'Positive'][m['predicted']]})\n")
#             f.write(f"True Label: {m['true']} ({['Negative', 'Neutral', 'Positive'][m['true']]})\n")

#             # Error analysis
#             if m['predicted'] == 0 and m['true'] == 2:
#                 f.write(f"Error Type: Extreme - Predicted Negative, Actually Positive\n")
#                 f.write(f"Possible Reason: Missing positive words, or negative words dominated\n")
#             elif m['predicted'] == 2 and m['true'] == 0:
#                 f.write(f"Error Type: Extreme - Predicted Positive, Actually Negative\n")
#                 f.write(f"Possible Reason: Sarcasm, negation not handled, or word list limitation\n")
#             elif m['predicted'] == 1 and m['true'] != 1:
#                 f.write(f"Error Type: Neutral misclassification - Missed sentiment signals\n")
#             elif m['true'] == 1 and m['predicted'] != 1:
#                 f.write(f"Error Type: False sentiment - Detected sentiment where none exists\n")
#             f.write("-"*100 + "\n")

#     print(f"\n✅ Detailed mismatch report saved to: {output_mismatch_file}")

#     return mismatches, accuracy

# 
def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", type=Path, default=root / "outputs" / "pred_label.txt")
    parser.add_argument("--labels", type=Path, default=root / "data" / "train_labels.txt")
    parser.add_argument("--output-dir", type=Path, default=root / "outputs")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    metrics, _ = compare_label_files(
        args.predictions, args.labels, args.output_dir / "mismatches.txt"
    )
    save_metrics_to_file(metrics, args.output_dir / "metrics_summary.txt")


if __name__ == "__main__":
    main()
