import numpy as np
import pandas as pd
import os

cwd = os.getcwd()
path = os.path.join(cwd, "gates_measles", "data", "wes_afro_sites.csv")
full_df = pd.read_csv(path)
df = full_df[full_df["country"]=="Cameroon"]

wastewater_sites = ["POINT DE DEVERSEMENT DES EFFLUENTS DE L'HOPITAL GÉNÉRAL DE DOUALA",
                    "POINT DE DEVERSEMENT DES EFFLUENTS DE L'HOPITAL LAQUINTINIE DE DOUALA",
                    "POINT DE REJET DES EFFLUENTS DE L'HOPITAL GENARAL DE YAOUNDE",
                    "POINT DE VERESEMENT DES EFFELUENTS DU CENTRE HOSPITALIER D'ESSOS"]

print(df[df["site_name"].isin(wastewater_sites)][["site_name", "site_population", "state"]])

lat = np.radians(df["site_lat"].to_numpy())
lon = np.radians(df["site_lng"].to_numpy())

dlat = lat[:, None] - lat[None, :]
dlon = lon[:, None] - lon[None, :]

a = (
    np.sin(dlat / 2) ** 2
    + np.cos(lat[:, None]) * np.cos(lat[None, :])
    * np.sin(dlon / 2) ** 2
)

# Clip for numerical stability
a = np.clip(a, 0, 1)

earth_radius_km = 6371.0088
distance_matrix_km = 2 * earth_radius_km * np.arctan2(
    np.sqrt(a), np.sqrt(1 - a)
)