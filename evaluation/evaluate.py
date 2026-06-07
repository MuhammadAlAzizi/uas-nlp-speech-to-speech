from jiwer import wer, cer
import pandas as pd

ground_truth = [
    "Aku mau book flight ke Jeddah minggu depan"
]

predictions = [
    "Aku mau book flight ke Jeddah minggu depan"
]

results = []

for gt, pred in zip(ground_truth, predictions):

    results.append({
        "ground_truth": gt,
        "prediction": pred,
        "WER": wer(gt, pred),
        "CER": cer(gt, pred)
    })

df = pd.DataFrame(results)

print(df)

df.to_excel("evaluation/results.xlsx", index=False)