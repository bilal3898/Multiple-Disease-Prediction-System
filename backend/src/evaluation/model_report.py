"""
Model Evaluation Report
-----------------------
Generates structured evaluation reports for trained models
"""

from typing import Dict
from src.evaluation.metrics import classification_metrics


def generate_model_report(
    model_name: str,
    y_true,
    y_pred,
    y_prob=None
) -> Dict:
    """
    Generate evaluation report for a model

    Parameters:
    - model_name: Name of the model (e.g., 'Heart Disease')
    - y_true: Ground truth labels
    - y_pred: Predicted class labels
    - y_prob: Predicted probabilities (optional)

    Returns:
    - dict containing model report
    """
    report = {
        "model_name": model_name,
        "metrics": classification_metrics(y_true, y_pred, y_prob)
    }

    return report
