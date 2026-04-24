import pandas as pd
import numpy as np
from scripts import ingestion 

def processing(ingested, N):
    refined = ingested["Time Series (Daily)"]
    dataFrame = pd.DataFrame(refined)
    transposed = dataFrame.T
    transposed = transposed["4. close"].astype(float)

    SMA = transposed.mean()
    SD = transposed.std()

    diff = transposed.diff()

    gains = diff.clip(lower=0).mean()
    losses = diff.clip(upper=0).abs().mean()


    RSI = 100 - (100 / (1 + (gains / losses)))

    return SMA, SD, RSI









