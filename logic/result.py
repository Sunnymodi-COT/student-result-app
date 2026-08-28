def calculate_result(marks:int):
    if marks >= 40:
        return "Pass"
    return "Fail"


result = calculate_result(55)
print(result)