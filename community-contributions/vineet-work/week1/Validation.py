import re


def find_numbers(text):
    """Return all meaningful numbers in a text, ignoring list numbering like 1, 2, 3."""
    found = re.findall(r"\d[\d,]*(?:\.\d+)?", text)
    numbers = {n.replace(",", "") for n in found}
    return {n for n in numbers if "." in n or int(n) >= 10}


def check_expected_figures(answer, expected_figures):
    """Test 1: every key figure must appear in the answer."""
    all_passed = True
    for figure in expected_figures:
        if figure in answer:
            print(f"PASS: {figure} found")
        else:
            print(f"FAIL: {figure} is missing")
            all_passed = False
    return all_passed


def check_no_invented_numbers(answer, report):
    """Test 2: every number in the answer must also appear in the report."""
    invented = find_numbers(answer) - find_numbers(report)
    if invented:
        print("WARNING: these numbers are not in the report:", invented)
        return False
    print("PASS: every number comes from the report")
    return True


def validate_summary(answer, report, expected_figures):
    """Run all tests and give an overall result."""
    print("--- Validation results ---")
    test1 = check_expected_figures(answer, expected_figures)
    test2 = check_no_invented_numbers(answer, report)
    if test1 and test2:
        print("OVERALL: PASSED")
    else:
        print("OVERALL: NEEDS REVIEW")