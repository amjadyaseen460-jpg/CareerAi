def check_ats(text: str, analysis: dict) -> dict:
    flags = []
    if analysis["email"] == "Not found": flags.append("Contact email was not detected.")
    if not any(analysis["sections"].values()): flags.append("Standard section headings were not detected.")
    if analysis["word_count"] < 120: flags.append("Resume text is short; confirm important details are included.")
    if len(text) > 0 and sum(ch.isalpha() for ch in text) / len(text) < 0.55:
        flags.append("The extracted text contains many non-letter characters; check formatting.")
    if not flags: flags.append("Basic text and section checks passed. This is not a guarantee of ATS acceptance.")
    return {"readability": "Good" if analysis["word_count"] >= 120 else "Needs review",
            "flags": flags, "note": "This is a heuristic ATS-readability check, not a test against a specific employer's ATS."}
