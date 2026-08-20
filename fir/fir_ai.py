"""
FIR-AI module.

Provides basic extraction and structuring of information
from a First Information Report (FIR) text.
"""

import re
from typing import Dict, List


def extract_fir_details(text: str) -> Dict[str, object]:
    """
    Extract basic FIR details from raw FIR text.

    Args:
        text: Raw FIR text.

    Returns:
        Dictionary containing extracted FIR information.
    """

    if not isinstance(text, str):
        raise TypeError("FIR text must be a string.")

    text = text.strip()

    result: Dict[str, object] = {
        "fir_number": None,
        "police_station": None,
        "date": None,
        "sections": [],
        "complainant": None,
        "accused": [],
        "incident_summary": text,
    }

    # ---------------------------------------------------------
    # Extract FIR number
    # Example: FIR No: 123/2026
    # ---------------------------------------------------------
    match = re.search(
        r"\bFIR\s*(?:No\.?|Number|#)?\s*[:\-]?\s*([A-Za-z0-9\/\-]+)",
        text,
        re.IGNORECASE,
    )

    if match:
        result["fir_number"] = match.group(1).strip()

    # ---------------------------------------------------------
    # Extract date
    # Supports:
    # 20/08/2026
    # 20-08-2026
    # 20/08/26
    # ---------------------------------------------------------
    match = re.search(
        r"\b(\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4})\b",
        text,
    )

    if match:
        result["date"] = match.group(1)

    # ---------------------------------------------------------
    # Extract police station
    # Example:
    # Police Station: Central Police Station
    # PS: Central Police Station
    # ---------------------------------------------------------
    match = re.search(
        r"(?:Police\s*Station|PS)\s*[:\-]\s*([^\n\r]+)",
        text,
        re.IGNORECASE,
    )

    if match:
        result["police_station"] = match.group(1).strip()

    # ---------------------------------------------------------
    # Extract legal sections
    # Examples:
    # Section: 420 IPC
    # Section 420 IPC
    # Sec. 66 IT Act
    # Section: 120B IPC
    # ---------------------------------------------------------
    section_matches = re.findall(
        r"(?:Section|Sec\.?)\s*[:\-]?\s*"
        r"([0-9]+(?:\s*[A-Za-z]+(?:\s+[A-Za-z]+)?)?)",
        text,
        re.IGNORECASE,
    )

    if section_matches:
        result["sections"] = [
            section.strip(" .,:;")
            for section in section_matches
        ]

    # ---------------------------------------------------------
    # Extract complainant
    # Example:
    # Complainant: John Doe
    # ---------------------------------------------------------
    match = re.search(
        r"(?:Complainant|Complainant\s*Name)"
        r"\s*[:\-]\s*([^\n\r]+)",
        text,
        re.IGNORECASE,
    )

    if match:
        result["complainant"] = match.group(1).strip()

    # ---------------------------------------------------------
    # Extract accused
    # Example:
    # Accused: John Doe
    # Accused: John Doe, Rahul Kumar
    # ---------------------------------------------------------
    match = re.search(
        r"(?:Accused|Accused\s*Name)"
        r"\s*[:\-]\s*([^\n\r]+)",
        text,
        re.IGNORECASE,
    )

    if match:
        accused_text = match.group(1).strip()

        accused_list = [
            name.strip()
            for name in re.split(r",|;|\band\b", accused_text)
            if name.strip()
        ]

        result["accused"] = accused_list

    return result


def generate_fir_summary(text: str) -> str:
    """
    Generate a basic FIR summary.

    This is a baseline summarization function.
    A production AI/LLM-based summarization layer
    can be connected later.

    Args:
        text: Raw FIR text.

    Returns:
        A concise cleaned summary.
    """

    if not isinstance(text, str):
        raise TypeError("FIR text must be a string.")

    cleaned_text = " ".join(text.split())

    if not cleaned_text:
        return "No FIR information was provided."

    # Keep the baseline summary concise.
    if len(cleaned_text) > 500:
        return cleaned_text[:500].rstrip() + "..."

    return cleaned_text


def analyze_fir(text: str) -> Dict[str, object]:
    """
    Perform complete FIR analysis.

    This combines information extraction
    and summary generation.

    Args:
        text: Raw FIR text.

    Returns:
        Dictionary containing extracted FIR information
        and generated summary.
    """

    details = extract_fir_details(text)

    details["summary"] = generate_fir_summary(text)

    return details


# -------------------------------------------------------------
# Test / demonstration
# -------------------------------------------------------------
if __name__ == "__main__":

    sample_fir = """
    FIR No: 123/2026
    Police Station: Central Police Station
    Date: 20/08/2026
    Section: 420 IPC
    Complainant: Rahul Kumar
    Accused: John Doe, Arun Kumar

    The complainant reported that an unknown person
    committed an online financial fraud involving
    unauthorized transfer of money from his bank account.
    """

    print("=" * 60)
    print("FIR-AI ANALYSIS")
    print("=" * 60)

    result = analyze_fir(sample_fir)

    print("\nExtracted FIR Details:")
    print("-" * 40)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nFIR Summary:")
    print("-" * 40)
    print(result["summary"])

    print("\n" + "=" * 60)