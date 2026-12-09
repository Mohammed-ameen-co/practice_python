from copy import deepcopy
from numbers import Number

def is_numeric(value):
    return isinstance(value, Number) and not isinstance(value, bool)


def merge_dicts(*dicts):
    result = {}

    for dictionary in dicts:
        for key, value in dictionary.items():

            if key not in result:
                result[key] = deepcopy(value)

            elif isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = merge_dicts(result[key], value)

            elif is_numeric(result[key]) and is_numeric(value):
                result[key] += value

            else:
                result[key] = deepcopy(value)

    return result



d1 = {
    "marks": 40,
    "subjects": {"math": 20}
}

d2 = {
    "marks": 30,
    "subjects": {"math": 10, "english": 15}
}

d3 = {
    "marks": 20,
    "subjects": {"math": 5}
}

merged = merge_dicts(d1, d2, d3)

print(merged)

print(isinstance(10, int))       # True
print(isinstance(3.14, float))   # True
print(isinstance("Hello", str))  # True
print(isinstance([1, 2], list))  # True
print(isinstance(10, str))       # False
print(isinstance({"ameen":12}, dict))# True