#!/usr/bin/env python3
"""
Append a row to a Google Sheet.

Usage:
    python3 append_row.py <spreadsheet_id> <tab_name> <col1> <col2> ... <colN>

Example:
    python3 append_row.py <OUTREACH_SHEET_ID> Sheet1 \
        "42" "Waystar" "Healthcare RCM" "Healthcare RCM platform" \
        "Public (NASDAQ: WAY)" "EQT" "H" "2" \
        "Alexander Walker" "Strategic Partner Support Manager" \
        "https://linkedin.com/in/alexander-walker" \
        "Custom healthcare payment solutions — investigation before the fix" \
        "LinkedIn Connected" "2026-06-05" "" "" "" \
        "PlayerZero ICP cluster (EnableComp). Intel gather before VP Eng approach."
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from integrations.google.sheets import append_rows


def main():
    if len(sys.argv) < 4:
        print("Usage: append_row.py <spreadsheet_id> <tab_name> <col1> [col2 ...]")
        sys.exit(1)

    spreadsheet_id = sys.argv[1]
    tab_name = sys.argv[2]
    row_values = sys.argv[3:]

    range_notation = f"{tab_name}!A:A"

    result = append_rows(
        spreadsheet_id=spreadsheet_id,
        range_notation=range_notation,
        values=[row_values],
    )

    updated_range = result.get("updates", {}).get("updatedRange", "unknown")
    print(f"Row appended to {updated_range}")


if __name__ == "__main__":
    main()
