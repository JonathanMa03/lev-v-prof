"""Build the PWT 11.0 cross-section and an eligibility audit."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "https://dataverse.nl/api/access/datafile/554105"
DOI = "https://doi.org/10.34894/FABVLR"
YEAR = 2023
MEASURES = {"cgdpo": "log_output", "cn": "log_capital", "emp": "log_labor"}
IDENTIFIERS = ["countrycode", "country", "year"]


def download(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=destination.parent, suffix=".tmp", delete=False) as temp:
        temporary_path = Path(temp.name)
        try:
            with requests.get(SOURCE, stream=True, timeout=(10, 60)) as response:
                response.raise_for_status()
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    temp.write(chunk)
            temp.close()
            temporary_path.replace(destination)
        finally:
            temporary_path.unlink(missing_ok=True)


def read_workbook(workbook):
    return pd.read_excel(workbook, sheet_name="Data", usecols=IDENTIFIERS + list(MEASURES))


def select_cross_section(raw):
    rows = raw.loc[raw["year"].eq(YEAR)].sort_values("countrycode").copy()
    if rows.empty or rows[IDENTIFIERS].isna().any().any() or not rows["countrycode"].is_unique:
        raise ValueError(f"Expected one row per identified country in {YEAR}.")

    return rows


def audit_eligibility(rows):
    audit = rows[IDENTIFIERS].copy()
    for name in MEASURES:
        values = pd.to_numeric(rows[name], errors="raise")
        audit[name] = np.select(
            [values.isna(), ~np.isfinite(values), values.le(0)],
            ["missing", "nonfinite", "nonpositive"],
            default="valid",
        )
    audit["eligible"] = audit[list(MEASURES)].eq("valid").all(axis=1)
    return audit


def construct_sample(rows, audit):
    sample = rows.loc[audit["eligible"], IDENTIFIERS + list(MEASURES)].copy()
    for name, logged in MEASURES.items():
        sample[logged] = np.log(sample[name].astype(float))
    if sample.empty or sample[list(MEASURES.values())].nunique().min() < 2:
        raise ValueError("The eligible sample has insufficient variation.")

    return sample


def write_outputs(workbook, sample, audit):
    processed = ROOT / "data/processed"
    metadata = ROOT / "data/metadata"
    processed.mkdir(parents=True, exist_ok=True)
    metadata.mkdir(parents=True, exist_ok=True)
    sample.to_csv(processed / "pwt_cross_section.csv", index=False)
    audit.to_csv(metadata / "eligibility.csv", index=False)
    (metadata / "provenance.json").write_text(
        json.dumps({
            "release": "Penn World Table 11.0",
            "doi": DOI,
            "official_download_url": SOURCE,
            "workbook": workbook.name,
            "sha256": hashlib.sha256(workbook.read_bytes()).hexdigest(),
            "sheet": "Data",
            "year": YEAR,
            "countries_in_source": len(audit),
            "countries_eligible": len(sample),
            "variable_status_counts": {
                key: audit[key].value_counts().to_dict() for key in MEASURES
            },
        }, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Prepared {len(sample)} of {len(audit)} countries for {YEAR}.")


def prepare(workbook):
    rows = select_cross_section(read_workbook(workbook))
    audit = audit_eligibility(rows)
    sample = construct_sample(rows, audit)
    write_outputs(workbook, sample, audit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Use an existing official PWT 11.0 workbook.")
    arguments = parser.parse_args()
    workbook = arguments.workbook or ROOT / "data/raw/pwt110.xlsx"
    if arguments.workbook is None and not workbook.exists():
        download(workbook)
    prepare(workbook)
