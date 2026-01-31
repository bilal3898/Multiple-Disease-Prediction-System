"""
Evaluation Metrics
------------------
Reusable functions for evaluating ML classification models
"""

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)


def classification_metrics(y_true, y_pred, y_prob=None) -> dict:
    """
    Compute standard classification metrics

    Parameters:
    - y_true: Ground truth labels
    - y_pred: Predicted class labels
    - y_prob: Predicted probabilities (optional)

    Returns:
    - dict of metrics
    """
    metrics = {
        "accuracy": round(accuracy_score(y_true, y_pred), 4),
        "precision": round(precision_score(y_true, y_pred), 4),
        "recall": round(recall_score(y_true, y_pred), 4),
        "f1_score": round(f1_score(y_true, y_pred), 4),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist()
    }

    if y_prob is not None:
        metrics["roc_auc"] = round(roc_auc_score(y_true, y_prob), 4)

    return metrics
