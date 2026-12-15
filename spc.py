"""Classical variable-data SPC calculations for subgroup sizes 2–10."""
import numpy as np
import pandas as pd

# Constants: subgroup size -> (A2, D3, D4, d2)
CONSTANTS = {
    2: (1.880, 0.000, 3.267, 1.128),
    3: (1.023, 0.000, 2.574, 1.693),
    4: (0.729, 0.000, 2.282, 2.059),
    5: (0.577, 0.000, 2.114, 2.326),
    6: (0.483, 0.000, 2.004, 2.534),
    7: (0.419, 0.076, 1.924, 2.704),
    8: (0.373, 0.136, 1.864, 2.847),
    9: (0.337, 0.184, 1.816, 2.970),
    10: (0.308, 0.223, 1.777, 3.078),
}

def subgroup_statistics(values, subgroup_size):
    arr = np.asarray(values, dtype=float)
    if subgroup_size not in CONSTANTS:
        raise ValueError("Subgroup size must be between 2 and 10.")
    if arr.ndim != 1 or len(arr) == 0 or len(arr) % subgroup_size:
        raise ValueError("Measurements must be a non-empty 1D sequence divisible by subgroup size.")
    if not np.isfinite(arr).all():
        raise ValueError("Measurements must all be finite numbers.")
    groups = arr.reshape(-1, subgroup_size)
    return pd.DataFrame({
        "subgroup": np.arange(1, len(groups) + 1),
        "mean": groups.mean(axis=1),
        "range": np.ptp(groups, axis=1),
    })

def xbar_r_limits(stats, subgroup_size):
    if subgroup_size not in CONSTANTS:
        raise ValueError("Subgroup size must be between 2 and 10.")
    a2, d3, d4, _ = CONSTANTS[subgroup_size]
    xbarbar = float(stats["mean"].mean())
    rbar = float(stats["range"].mean())
    return {
        "xbar_cl": xbarbar,
        "xbar_ucl": xbarbar + a2 * rbar,
        "xbar_lcl": xbarbar - a2 * rbar,
        "r_cl": rbar,
        "r_ucl": d4 * rbar,
        "r_lcl": d3 * rbar,
    }

def capability(values, lsl, usl, subgroup_size):
    if lsl >= usl:
        raise ValueError("LSL must be less than USL.")
    if subgroup_size not in CONSTANTS:
        raise ValueError("Subgroup size must be between 2 and 10.")
    arr = np.asarray(values, dtype=float)
    if len(arr) < subgroup_size or not np.isfinite(arr).all():
        raise ValueError("Provide enough finite measurements.")
    _, _, _, d2 = CONSTANTS[subgroup_size]
    stats = subgroup_statistics(arr, subgroup_size)
    sigma_within = float(stats["range"].mean() / d2)
    if sigma_within <= 0:
        raise ValueError("Within-subgroup variation is zero; capability is undefined.")
    mean = float(arr.mean())
    cp = (usl - lsl) / (6 * sigma_within)
    cpk = min(usl - mean, mean - lsl) / (3 * sigma_within)
    return {"mean": mean, "sigma_within": sigma_within, "cp": cp, "cpk": cpk}
