"""Mixed layer depth from a density threshold, applied identically to model and observations.

Criterion: depth where potential density first exceeds its 10 m value by 0.03 kg m-3.
"""
import numpy as np

REF_DEPTH = 10.0   # m
THRESHOLD = 0.03   # kg m-3


def mld_profile(depth, sigma, ref_depth=REF_DEPTH, threshold=THRESHOLD):
    """depth positive downwards (m), sigma potential density; returns MLD in m or NaN."""
    depth = np.asarray(depth, float); sigma = np.asarray(sigma, float)
    ok = np.isfinite(depth) & np.isfinite(sigma)
    depth, sigma = depth[ok], sigma[ok]
    if depth.size < 2 or depth.min() > ref_depth:
        return np.nan
    order = np.argsort(depth); depth, sigma = depth[order], sigma[order]
    s_ref = np.interp(ref_depth, depth, sigma)
    below = depth > ref_depth
    d, s = depth[below], sigma[below]
    idx = np.nonzero(s > s_ref + threshold)[0]
    if idx.size == 0:
        return d[-1] if d.size else np.nan        # mixed to the deepest observation
    i = idx[0]
    if i == 0:
        return np.interp(s_ref + threshold, [s_ref, s[0]], [ref_depth, d[0]])
    return np.interp(s_ref + threshold, s[i-1:i+1], d[i-1:i+1])


def mld_gotm(ds, var="rho"):
    """MLD time series from a GOTM output dataset (xarray). Uses the z coordinate."""
    z = ds["z"].squeeze().values          # negative downwards, (time, z) or (z,)
    rho = ds[var].squeeze().values
    if z.ndim == 1:
        z = np.broadcast_to(z, rho.shape)
    return np.array([mld_profile(-z[t], rho[t]) for t in range(rho.shape[0])])
