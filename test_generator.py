
def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"


def generate_test_cases(test_inputs):
    test_cases = []

    for index, num in enumerate(test_inputs, start=1):

        result = check_number(num)

        if num > 0:
            category = "Positive Test"
        elif num < 0:
            category = "Negative Test"
        else:
            category = "Edge Test"

        case = {
            "test_case_id": f"TC{index:02d}",
            "input": num,
            "expected_output": result,
            "category": category
        }

        test_cases.append(case)

    return test_cases

