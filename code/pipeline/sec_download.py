"""
SEC Financial Statement Data Sets acquisition utilities.

README references
-----------------
Section 7: Data Source
Section 13: Data Engineering and Validation
Section 26: Implementation Roadmap
Section 27: Feasibility Gates

This module handles acquisition and archive inspection only.

It does not perform:
    - Industry selection
    - Financial concept mapping
    - Accounting validation
    - Financial panel construction
    - Statistical modeling
"""

from __future__ import annotations

import hashlib
import json
import os
import time
import zipfile

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


# ============================================================
# 1. Constants
# ============================================================

SEC_FSDS_BASE_URL = (
    "https://www.sec.gov/files/dera/data/"
    "financial-statement-data-sets"
)

EXPECTED_TABLES = (
    "sub.txt",
    "num.txt",
    "tag.txt",
    "pre.txt",
)

REQUEST_INTERVAL = 0.25

CHUNK_SIZE = 1024 * 1024


# ============================================================
# 2. SEC HTTP Client
# ============================================================

class SECClient:
    """
    HTTP client for downloading SEC resources.

    Requests are throttled sequentially within this client.
    Automatic retries handle selected transient HTTP failures.
    """

    def __init__(
        self,
        user_agent: str,
        request_interval: float = REQUEST_INTERVAL,
    ):

        if not user_agent or "@" not in user_agent:
            raise ValueError(
                "Provide an identifying SEC User-Agent "
                "containing a valid contact email."
            )

        if request_interval < 0.2:
            raise ValueError(
                "Use a request interval of at least 0.2 seconds."
            )

        self.request_interval = request_interval
        self._last_request = 0.0

        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": user_agent,
            "Accept-Encoding": "gzip, deflate",
        })

        retry = Retry(
            total=4,
            connect=4,
            read=4,
            status=4,
            backoff_factor=2,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"],
            respect_retry_after_header=True,
        )

        adapter = HTTPAdapter(max_retries=retry)

        self.session.mount("https://", adapter)

    def get(self, url: str, **kwargs):
        """Execute a throttled HTTP GET request."""

        elapsed = time.monotonic() - self._last_request

        if elapsed < self.request_interval:
            time.sleep(self.request_interval - elapsed)

        self._last_request = time.monotonic()

        response = self.session.get(url, **kwargs)
        response.raise_for_status()

        return response

    def close(self):
        """Close the underlying HTTP session."""

        self.session.close()


# ============================================================
# 3. Archive Identification
# ============================================================

def fsds_archive_name(year: int, quarter: int) -> str:
    """
    Construct the SEC quarterly archive filename.
    """

    if year < 2009:
        raise ValueError(
            "Financial Statement Data Sets begin in 2009."
        )

    if quarter not in {1, 2, 3, 4}:
        raise ValueError(
            "Quarter must be one of 1, 2, 3, or 4."
        )

    return f"{year}q{quarter}.zip"


def fsds_archive_url(year: int, quarter: int) -> str:
    """
    Construct the SEC quarterly archive URL.
    """

    filename = fsds_archive_name(year, quarter)

    return f"{SEC_FSDS_BASE_URL}/{filename}"


# ============================================================
# 4. File Integrity
# ============================================================

def compute_sha256(path: Path) -> str:
    """Compute the SHA-256 checksum of a local file."""

    digest = hashlib.sha256()

    with Path(path).open("rb") as file:

        for chunk in iter(
            lambda: file.read(CHUNK_SIZE),
            b"",
        ):
            digest.update(chunk)

    return digest.hexdigest()


def validate_fsds_archive(
    archive_path: Path,
    check_crc: bool = True,
) -> dict:
    """
    Validate ZIP structure and required table availability.

    This checks archive integrity, not accounting validity.
    """

    archive_path = Path(archive_path)

    if not archive_path.is_file():
        raise FileNotFoundError(archive_path)

    if not zipfile.is_zipfile(archive_path):
        raise ValueError(
            f"Not a valid ZIP archive: {archive_path}"
        )

    with zipfile.ZipFile(archive_path, "r") as archive:

        members = archive.namelist()

        filenames = {
            Path(member).name.lower()
            for member in members
            if not member.endswith("/")
        }

        missing_tables = [
            table
            for table in EXPECTED_TABLES
            if table not in filenames
        ]

        if missing_tables:
            raise ValueError(
                f"Missing required tables: {missing_tables}\n"
                f"Actual archive members: {members}"
            )

        if check_crc:

            corrupted_member = archive.testzip()

            if corrupted_member is not None:
                raise ValueError(
                    f"Corrupted ZIP member: "
                    f"{corrupted_member}"
                )

    return {
        "archive": archive_path.name,
        "valid_zip": True,
        "required_tables_present": True,
        "crc_checked": check_crc,
        "size_bytes": archive_path.stat().st_size,
        "members": members,
    }


# ============================================================
# 5. Download and Cache
# ============================================================

def download_fsds_archive(
    client: SECClient,
    year: int,
    quarter: int,
    output_dir: Path,
    metadata_dir: Path,
    overwrite: bool = False,
) -> Path:
    """
    Download one quarterly SEC Financial Statement Data Sets
    archive.

    Existing valid archives are reused unless overwrite=True.

    Newly downloaded ZIP files are validated before being moved
    into the raw data directory.
    """

    output_dir = Path(output_dir)
    metadata_dir = Path(metadata_dir)

    output_dir.mkdir(parents=True, exist_ok=True)
    metadata_dir.mkdir(parents=True, exist_ok=True)

    filename = fsds_archive_name(year, quarter)
    url = fsds_archive_url(year, quarter)

    destination = output_dir / filename

    temporary_path = output_dir / f"{filename}.part"

    metadata_path = (
        metadata_dir
        / f"fsds_{year}q{quarter}_download.json"
    )

    # --------------------------------------------------------
    # Reuse valid cached archive
    # --------------------------------------------------------

    if destination.exists() and not overwrite:

        validate_fsds_archive(destination)

        print(f"Using cached archive: {destination.name}")

        return destination

    # --------------------------------------------------------
    # Download
    # --------------------------------------------------------

    print(f"Downloading: {filename}")
    print(f"Source: {url}")

    try:

        with client.get(
            url,
            stream=True,
            timeout=(30, 180),
        ) as response:

            response_metadata = {
                "final_url": response.url,
                "content_type": response.headers.get(
                    "Content-Type"
                ),
                "last_modified": response.headers.get(
                    "Last-Modified"
                ),
                "etag": response.headers.get("ETag"),
            }

            with temporary_path.open("wb") as file:

                for chunk in response.iter_content(
                    chunk_size=CHUNK_SIZE
                ):

                    if chunk:
                        file.write(chunk)

        # Validate before accepting the download.

        validation = validate_fsds_archive(
            temporary_path,
            check_crc=True,
        )

        checksum = compute_sha256(temporary_path)

        os.replace(temporary_path, destination)

    except Exception as exc:

        print(f"Download or validation failed: {exc}")

        if temporary_path.exists():
            print(
                f"Temporary archive retained for inspection: "
                f"{temporary_path}"
            )

        raise

    # --------------------------------------------------------
    # Save download provenance
    # --------------------------------------------------------

    metadata = {
        "source": "SEC Financial Statement Data Sets",
        "release_year": year,
        "release_quarter": quarter,
        "filename": filename,
        "source_url": url,
        "downloaded_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "size_bytes": destination.stat().st_size,
        "sha256": checksum,
        "required_tables_present": (
            validation["required_tables_present"]
        ),
        "crc_checked": validation["crc_checked"],
        **response_metadata,
    }

    with metadata_path.open("w", encoding="utf-8") as file:

        json.dump(metadata, file, indent=4)

    size_mb = destination.stat().st_size / (1024 ** 2)

    print(f"Download complete: {size_mb:.2f} MiB")
    print(f"Saved to: {destination}")
    print(f"Metadata: {metadata_path}")

    return destination


# ============================================================
# 6. Archive Inventory
# ============================================================

def inspect_archive(
    archive_path: Path,
) -> pd.DataFrame:
    """
    Return an inventory of files contained in an SEC archive.

    No files are extracted or modified.
    """

    records = []

    with zipfile.ZipFile(archive_path, "r") as archive:

        for member in archive.infolist():

            if member.is_dir():
                continue

            records.append({
                "filename": member.filename,
                "compressed_bytes": member.compress_size,
                "uncompressed_bytes": member.file_size,
                "compressed_mib": (
                    member.compress_size / 1024 ** 2
                ),
                "uncompressed_mib": (
                    member.file_size / 1024 ** 2
                ),
                "crc": member.CRC,
            })

    return pd.DataFrame(records)


# ============================================================
# 7. Table Location
# ============================================================

def locate_table(
    archive: zipfile.ZipFile,
    table_name: str,
) -> str:
    """
    Locate a named TSV file within a ZIP archive.
    """

    matches = [
        member
        for member in archive.namelist()
        if not member.endswith("/")
        and Path(member).name.lower() == table_name.lower()
    ]

    if len(matches) != 1:

        raise ValueError(
            f"Expected exactly one {table_name}; "
            f"found {len(matches)}."
        )

    return matches[0]


# ============================================================
# 8. Read Table Preview
# ============================================================

def preview_table(
    archive_path: Path,
    table_name: str,
    nrows: int = 5,
) -> pd.DataFrame:
    """
    Read a small preview directly from a compressed TSV file.

    All fields are initially read as strings to avoid premature
    type inference or identifier conversion.
    """

    with zipfile.ZipFile(archive_path, "r") as archive:

        member = locate_table(archive, table_name)

        with archive.open(member) as file:

            return pd.read_csv(
                file,
                sep="\t",
                dtype="string",
                nrows=nrows,
                encoding="utf-8",
                keep_default_na=False,
                na_values=[""],
            )


# ============================================================
# 9. Schema Inspection
# ============================================================

def inspect_table_schema(
    archive_path: Path,
) -> pd.DataFrame:
    """
    Inspect the actual columns of each required SEC table.

    Only table headers are read.
    """

    records = []

    for table_name in EXPECTED_TABLES:

        header = preview_table(
            archive_path=archive_path,
            table_name=table_name,
            nrows=0,
        )

        for position, column in enumerate(
            header.columns,
            start=1,
        ):

            records.append({
                "table": table_name,
                "position": position,
                "column": column,
            })

    return pd.DataFrame(records)