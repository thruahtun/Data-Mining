from lesson1_2 import df
import pandas as pd


encoded_df = pd.get_dummies( 
    df,
    columns=["drink"],
    dtype=int
)

print(encoded_df[
    [
        "customer_id",
        "drink_Expresso",
        "drink_Latte",
        "drink_Mocha"
    ]
])