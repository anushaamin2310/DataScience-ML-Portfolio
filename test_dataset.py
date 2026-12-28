from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
def test_demo_data_schema_and_uniqueness():
    df = pd.read_csv(ROOT / "data" / "illustrative_synthetic_panel.csv")
    expected = {"provider_id", "provider_name", "year", "level_group", "enrolments"}
    assert expected.issubset(df.columns)
    assert not df.duplicated(["provider_id", "year", "level_group"]).any()
    assert (df["enrolments"] >= 0).all()
    assert set(df["level_group"]) == {"undergraduate", "postgraduate"}
