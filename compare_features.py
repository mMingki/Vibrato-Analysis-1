import pandas as pd

nv = pd.read_csv("features/novibrato_eGeMAPSv01b.csv", comment='@', header=None)
v  = pd.read_csv("features/vibrato_eGeMAPSv01b.csv", comment='@', header=None)

cols = [
    "F0_std",
    "F0_range",
    "loudness_mean",
    "loudness_std",
    "spectral_flux"
]

nv_vals = nv.iloc[0, [2, 6, 11, 12, 21]]
v_vals  = v.iloc[0,  [2, 6, 11, 12, 21]]

result = pd.DataFrame({
    "feature": cols,
    "no_vibrato": nv_vals.values,
    "vibrato": v_vals.values,
    "difference": v_vals.values - nv_vals.values
})

print(result)