def arithmetic_arranger(problems, show_results=False):
    split = list()
    arranged_problems = ""
    if len(problems) > 5:
        return "Error: Too many problems."

    for i in problems:
        split.append(i.split(" "))

    bigger_number = list()
    
    for i in split:
        if i[1] != "+" and i[1] != "-":
            return "Error: Operator must be '+' or '-'."

        if len(i[0]) > 4 or len(i[2]) > 4:
            return "Error: Numbers cannot be more than four digits."

        if not i[0].isdigit() or not i[2].isdigit():
            return "Error: Numbers must only contain digits."

        if len(i[0]) >= len(i[2]):
            bigger_number.append(len(i[0]))
        else:
            bigger_number.append(len(i[2]))

    first_row = ""
    second_row = ""
    separator = ""
    results_row = ""
    for i, var in enumerate(split):
        empty = ""
        result = str()

        if var[1] == "+":
            result = str(int(var[0]) + int(var[2]))
        else:
            result = str(int(var[0]) - int(var[2]))

        if i == len(split) - 1:
            first_row += empty.rjust((bigger_number[i] - len(var[0])) + 2) + f"{var[0]}\n"

            second_row += var[1] + empty.rjust((bigger_number[i] - len(var[2])) + 1) + f"{var[2]}\n"

            separator += empty.rjust(bigger_number[i] + 2, "-")

            results_row += empty.rjust((bigger_number[i] - len(result)) + 2) + f"{result}"

        else:
            first_row += empty.rjust((bigger_number[i] - len(var[0])) + 2) + var[0] + "    "

            second_row += f"{var[1]}" + empty.rjust((bigger_number[i] - len(var[2])) + 1) + var[2] + "    "

            separator += empty.rjust(bigger_number[i] + 2, "-") + "    "

            results_row += empty.rjust((bigger_number[i] - len(result)) + 2) + f"{result}    "

    arranged_problems = first_row + second_row + separator

    if show_results:
        arranged_problems = first_row + second_row + separator+"\n" + results_row
        
    return arranged_problems