from sklearn.metrics import f1_score, balanced_accuracy_score, confusion_matrix
from sklearn.model_selection import GroupKFold
import numpy as np

def evaluate(model, X, y, groups, n_splits=5):
    """Validation croisée par blocs. Retourne F1 macro, exactitude équilibrée, prédictions."""
    pred = np.empty(len(y), dtype=int)
    for tr, te in GroupKFold(n_splits=n_splits).split(X, y, groups):
        model.fit(X.iloc[tr], y.iloc[tr])
        pred[te] = model.predict(X.iloc[te])
    return f1_score(y, pred, average="macro"), balanced_accuracy_score(y, pred), pred