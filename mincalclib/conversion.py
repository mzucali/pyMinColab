import pandas as pd


class conversioni:
    """Conversion utilities for pyMin output."""

    @staticmethod
    def exportAX(df):
        """Export DataFrame in AX format (mineral, sample, oxides)."""
        oxide_cols = ['SiO2', 'TiO2', 'Al2O3', 'Cr2O3', 'Fe2O3', 'FeO',
                      'MgO', 'Na2O', 'CaO', 'K2O']
        for _, row in df.iterrows():
            print(row['mineral'], row['Sample'])
            print(*[row.get(c, 0) for c in oxide_cols])
            print("*")
        print("conversion to AX done")
