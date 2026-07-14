def get_grade(avg, pass_mark=40):
    if avg >= pass_mark:
        return "Pass"
    else:
        return "Fail"
def calculate_average(*marks):
    avg = sum(marks) / len(marks)
    return avg