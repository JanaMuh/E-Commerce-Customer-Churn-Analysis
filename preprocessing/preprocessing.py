"""Input preprocessing for the E-Commerce churn model.

Reproduces Week 04 steps 1-6 for new inputs using statistics fitted on the
TRAINING split only (medians, categories, column order). Nothing is fitted here.
"""
import json
import os

import numpy as np
import pandas as pd

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "preprocessing_artifacts.json"), encoding="utf-8") as _f:
    ART = json.load(_f)

NUM_INPUTS = ART["numeric_inputs"]
CAT_INPUTS = ART["categorical_inputs"]
REQUIRED = ART["required_inputs"]
MISSING_FLAG_COLS = ART["missing_flag_cols"]
MEDIANS = ART["medians"]
FEATURE_ORDER = ART["feature_order"]

LABEL_FIX = {
    "PreferredLoginDevice": {"Phone": "Mobile Phone"},
    "PreferredPaymentMode": {"CC": "Credit Card", "COD": "Cash on Delivery"},
    "PreferedOrderCat": {"Mobile": "Mobile Phone"},
}


def _is_missing(v):
    return v is None or (isinstance(v, str) and v.strip() == "") or bool(pd.isna(v))


def _clean_label(col, v):
    """Week 04 step 1: strip spaces and unify equivalent labels."""
    if _is_missing(v):
        return np.nan
    v = str(v).strip()
    return LABEL_FIX.get(col, {}).get(v, v)


def preprocess_frame(raw: pd.DataFrame) -> pd.DataFrame:
    """Raw customer rows -> model features (same columns and order as training)."""
    df = raw.reindex(columns=NUM_INPUTS + CAT_INPUTS).copy()

    for c in CAT_INPUTS:
        df[c] = df[c].map(lambda v, c=c: _clean_label(c, v))

    # Missing flags are read BEFORE imputation, then training medians fill the gaps
    flags = {}
    for c in NUM_INPUTS:
        df[c] = pd.to_numeric(df[c], errors="coerce")
        if c in MISSING_FLAG_COLS:
            flags[c + "_Missing"] = df[c].isna().astype(int)
        df[c] = df[c].fillna(MEDIANS[c])

    df = pd.get_dummies(df, columns=CAT_INPUTS, dtype=int)

    # Engineered features (after imputation, as in Week 04)
    df["IsNewCustomer"] = (df["Tenure"] <= 1).astype(int)
    df["NewCustomerComplained"] = df["IsNewCustomer"] * df["Complain"]
    df["NewCustomerOrders"] = df["IsNewCustomer"] * df["OrderCount"]
    for name, values in flags.items():
        df[name] = values

    # Same columns, same order; dropped columns disappear, absent dummies become 0
    return df.reindex(columns=FEATURE_ORDER, fill_value=0).astype(float)


def preprocess_input(raw: dict) -> pd.DataFrame:
    """One customer (dict of raw inputs) -> one-row DataFrame for model.predict."""
    return preprocess_frame(pd.DataFrame([raw]))


def validate_input(raw: dict) -> list:
    """Return a list of error messages (empty list = valid input)."""
    errors = []
    for c in REQUIRED:
        if _is_missing(raw.get(c)):
            errors.append(f"{c} is required")
    for c in NUM_INPUTS:
        v = raw.get(c)
        if _is_missing(v):
            continue
        try:
            x = float(v)
        except (TypeError, ValueError):
            errors.append(f"{c} must be a number")
            continue
        r = ART["ranges"][c]
        if not (r["min"] <= x <= r["max"]):
            errors.append(f"{c} must be between {r['min']:g} and {r['max']:g}")
        elif r["type"] == "integer" and x % 1 != 0:
            errors.append(f"{c} must be a whole number")
    for c in CAT_INPUTS:
        v = raw.get(c)
        if _is_missing(v):
            continue
        if _clean_label(c, v) not in ART["categories"][c]:
            errors.append(f"{c} must be one of {ART['categories'][c]}")
    return errors


def predict_churn(raw: dict, model, threshold: float = 0.5) -> dict:
    """Validate, preprocess and score one customer."""
    errors = validate_input(raw)
    if errors:
        raise ValueError("; ".join(errors))
    prob = float(model.predict_proba(preprocess_input(raw))[0, 1])
    return {"churn_probability": prob, "churn": int(prob >= threshold)}
