
import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_patterns(records):

    df = pd.DataFrame(records)

    model = IsolationForest(contamination=0.2)
    df["anomaly"] = model.fit_predict(df)

    issues = df[df["anomaly"] == -1]

    return {
        "total_records": len(df),
        "issues_found": len(issues),
        "issue_rows": issues.to_dict(orient="records")
    }
