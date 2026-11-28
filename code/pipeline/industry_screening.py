"""
Historical company universe and industry screening.

README references
-----------------
Section 8: Industry Selection
Section 9: Sample Design
Section 13: Data Engineering and Validation
Section 27: Feasibility Gates

This module investigates the historical filing population
independently of financial concept availability.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

import pandas as pd

from sec_download import locate_table


# ============================================================
# 1. Required Submission Fields
# ============================================================

SUBMISSION_COLUMNS = [
    "adsh",
    "cik",
    "name",
    "sic",
    "countryinc",
    "stprinc",
    "form",
    "period",
    "fy",
    "fp",
    "fye",
    "filed",
    "accepted",
    "prevrpt",
    "nciks",
    "aciks",
]


# ============================================================
# 2. Load Submission Table
# ============================================================

def load_submissions(
    archive_path: Path,
) -> pd.DataFrame:
    """
    Load submission metadata from an SEC archive.

    Preserve raw identifiers and accounting metadata.
    """

    with zipfile.ZipFile(archive_path, "r") as archive:

        member = locate_table(archive, "sub.txt")

        with archive.open(member) as file:

            submissions = pd.read_csv(
                file,
                sep="\t",
                dtype="string",
                usecols=SUBMISSION_COLUMNS,
                encoding="utf-8",
                keep_default_na=False,
                na_values=[""],
            )

    submissions["source_archive"] = Path(
        archive_path
    ).name

    return submissions


# ============================================================
# 3. Missingness Investigation
# ============================================================

def summarize_missingness(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Summarize missing values without dropping observations.
    """

    return pd.DataFrame({
        "column": df.columns,
        "missing_count": df.isna().sum().values,
        "missing_fraction": df.isna().mean().values,
    }).sort_values(
        "missing_fraction",
        ascending=False,
    ).reset_index(drop=True)


# ============================================================
# 4. Submission Identifier Validation
# ============================================================

def audit_submission_identifiers(
    submissions: pd.DataFrame,
) -> pd.Series:
    """
    Investigate filing identifiers and registrant identifiers.

    Multiple filings per CIK are expected.
    Multiple rows per accession require investigation.
    """

    adsh_valid = submissions["adsh"].str.fullmatch(
        r"\d{10}-\d{2}-\d{6}",
        na=False,
    )

    cik_valid = submissions["cik"].str.fullmatch(
        r"\d{1,10}",
        na=False,
    )

    duplicate_adsh = submissions["adsh"].duplicated(
        keep=False
    )

    return pd.Series({
        "submission_rows": len(submissions),
        "unique_accessions": submissions["adsh"].nunique(),
        "unique_registrants": submissions["cik"].nunique(),
        "missing_accessions": submissions["adsh"].isna().sum(),
        "missing_ciks": submissions["cik"].isna().sum(),
        "invalid_accession_format": (~adsh_valid).sum(),
        "invalid_cik_format": (~cik_valid).sum(),
        "rows_with_duplicate_accessions": duplicate_adsh.sum(),
    })


# ============================================================
# 5. Reporting Date Preparation
# ============================================================

def prepare_submission_dates(
    submissions: pd.DataFrame,
) -> pd.DataFrame:
    """
    Parse reporting and filing dates.

    Retain original source fields for provenance.
    Invalid dates become NaT and remain auditable.
    """

    result = submissions.copy()

    result["period_date"] = pd.to_datetime(
        result["period"],
        format="%Y%m%d",
        errors="coerce",
    )

    result["filed_date"] = pd.to_datetime(
        result["filed"],
        format="%Y%m%d",
        errors="coerce",
    )

    result["fiscal_year"] = pd.to_numeric(
        result["fy"],
        errors="coerce",
    ).astype("Int64")

    result["filing_lag_days"] = (
        result["filed_date"]
        - result["period_date"]
    ).dt.days

    result["period_calendar_year"] = (
        result["period_date"].dt.year
    ).astype("Int64")

    return result


# ============================================================
# 6. Preliminary Eligibility Screening
# ============================================================

def flag_preliminary_eligibility(
    submissions: pd.DataFrame,
) -> pd.DataFrame:
    """
    Create preliminary submission-level eligibility flags.

    No financial availability filters are applied.

    SIC availability and multiple-registrant status are
    recorded separately rather than silently excluding firms.
    """

    result = submissions.copy()

    result["is_original_10k"] = (
        result["form"].eq("10-K").fillna(False)
    )

    result["is_10k_amendment"] = (
        result["form"].eq("10-K/A").fillna(False)
    )

    result["is_us_incorporated"] = (
        result["countryinc"].eq("US").fillna(False)
    )

    result["incorporation_known"] = (
        result["countryinc"].notna()
    )

    result["is_fy_reporting"] = (
        result["fp"].eq("FY").fillna(False)
    )

    result["valid_identifiers"] = (
        result["adsh"].str.fullmatch(
            r"\d{10}-\d{2}-\d{6}",
            na=False,
        )
        & result["cik"].str.fullmatch(
            r"\d{1,10}",
            na=False,
        )
    )

    result["valid_reporting_dates"] = (
        result["period_date"].notna()
        & result["filed_date"].notna()
        & result["filing_lag_days"].ge(0).fillna(False)
    )

    result["registrant_count"] = pd.to_numeric(
        result["nciks"],
        errors="coerce",
    ).astype("Int64")

    result["multiple_registrants"] = (
        result["registrant_count"].gt(1)
    )

    result["preliminary_eligible"] = (
        result["is_original_10k"]
        & result["is_us_incorporated"]
        & result["is_fy_reporting"]
        & result["valid_identifiers"]
        & result["valid_reporting_dates"]
    )

    return result


# ============================================================
# 7. Eligibility Attrition
# ============================================================

def summarize_eligibility(
    submissions: pd.DataFrame,
) -> pd.DataFrame:
    """
    Report sequential submission-level eligibility counts.

    The screening sequence is explicitly recorded.
    """

    stages = [
        ("All submissions", None),
        ("Original Form 10-K", "is_original_10k"),
        ("US incorporation", "is_us_incorporated"),
        ("Full fiscal year designation", "is_fy_reporting"),
        ("Valid identifiers", "valid_identifiers"),
        ("Valid reporting dates", "valid_reporting_dates"),
    ]

    remaining = submissions.copy()
    records = []

    for stage, condition in stages:

        previous_count = len(remaining)

        if condition is not None:

            remaining = remaining.loc[
                remaining[condition].fillna(False)
            ]

        records.append({
            "stage": stage,
            "submission_count": len(remaining),
            "unique_firms": remaining["cik"].nunique(),
            "submissions_removed": (
                previous_count - len(remaining)
            ),
            "fraction_of_original": (
                len(remaining) / len(submissions)
                if len(submissions) > 0
                else float("nan")
            ),
        })

    return pd.DataFrame(records)


# ============================================================
# 8. Firm-Period Duplicate Investigation
# ============================================================

def find_duplicate_firm_periods(
    submissions: pd.DataFrame,
) -> pd.DataFrame:
    """
    Identify multiple filings associated with the same
    registrant and reporting period.

    No automatic deduplication is performed.
    """

    keys = ["cik", "period_date"]

    mask = submissions.duplicated(
        subset=keys,
        keep=False,
    )

    return submissions.loc[mask].sort_values(
        ["cik", "period_date", "filed_date", "adsh"]
    )


# ============================================================
# 9. SIC Preparation
# ============================================================

def prepare_sic(
    submissions: pd.DataFrame,
) -> pd.DataFrame:
    """
    Preserve original SIC codes and construct provisional
    two-digit industry groups.

    Format validity is not equivalent to official SIC
    classification validity.
    """

    result = submissions.copy()

    sic_raw = result["sic"].str.strip()

    valid_format = (
        sic_raw.str.fullmatch(
            r"\d{1,4}",
            na=False,
        )
        & sic_raw.str.zfill(4).ne("0000").fillna(False)
    )

    result["sic_format_valid"] = valid_format

    result["sic4"] = (
        sic_raw.str.zfill(4).where(valid_format)
    )

    result["sic2"] = result["sic4"].str[:2]

    return result


# ============================================================
# 10. Industry Coverage
# ============================================================

def summarize_industry_coverage(
    submissions: pd.DataFrame,
    industry_column: str = "sic2",
) -> pd.DataFrame:
    """
    Summarize industry coverage at the submission level.

    These counts are not counts of usable financial
    observations or validated consecutive firm-year pairs.
    """

    if industry_column not in {"sic2", "sic4"}:

        raise ValueError(
            "industry_column must be sic2 or sic4."
        )

    summary = (
        submissions
        .groupby(
            industry_column,
            dropna=False,
        )
        .agg(
            submission_count=("adsh", "size"),
            unique_firms=("cik", "nunique"),
            unique_accessions=("adsh", "nunique"),
        )
        .reset_index()
        .sort_values(
            "unique_firms",
            ascending=False,
        )
        .reset_index(drop=True)
    )

    return summary