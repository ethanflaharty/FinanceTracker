import json

def load_variable(variable_name):
    try:
        with open(f'{variable_name}.json', 'r') as f:
            variable = json.load(f)
    except FileNotFoundError:
        variable = 0
    return variable

def save_variable(variable_name, variable_value):
    with open(f'{variable_name}.json', 'w') as f:
        json.dump(variable_value, f)