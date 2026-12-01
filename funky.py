import numpy as np
import math

# AI generated function - unvalidated
def create_function(func_str: str, var_names=['x', 'a', 'b', 'c', 'd', 'f']):
    # Extract variables present in the user string
    # Ensure 'x' is always first
    used_vars = [v for v in var_names if v in func_str]
    if 'x' not in used_vars:
        used_vars.insert(0, 'x')

    # Construct standard function definition string
    # Example: "def dynamic_func(x, a, b):\n    return a * np.exp(-b * x)"
    args_str = ", ".join(used_vars)
    code = f"def dynamic_func({args_str}):\n    return {func_str}"

    # Execute code in a controlled context
    local_env = {}
    global_env = {'np': np, 'math': math}
    exec(code, global_env, local_env)

    func = local_env['dynamic_func']
    # Attach helper attributes so the rest of your script stays intact
    func.numvar = len(used_vars)
    func.func_str = func_str

    return func

# # parameters = ("a","b")
# def dflt_func_exp(x, a, b):
#     return a * np.exp(-b * x)
#
# # parameters = ("a","b")
# def dflt_func_dbl_exp(x, a, b, c, d):
#     return a * (np.exp(-b * x) - np.exp(-c * x)) + d
#
# # parameters = ("a","b")
# def dflt_func_exp_s(x, a, b, c):
#     return a * np.exp(-b * (x + c))
#
# # parameters = ("a","b")
# def dflt_func_dbl_exp_ind(x, a, b, c, d, f):
#     return a * np.exp(-b * x) - c * np.exp(-d * x) + f
#
# # parameters = ("a","b")
# def dflt_func_poly(x, a, b, c, d, f):
#     return a * x**4 + b * x**3 + c * x**2 + d * x + f

#==============================================================================

# def func(x, a, func_txt: str):
#   return eval(func_txt)

# Restrict variables to prevent malicous function formation
# class Function:
#     def __init__(self, function: str, numvar: int):
#         self.func = lambda x, a: eval(function)
#         self.numvar = numvar
#
# my_func = Function(usr_func, 2)
# print(f"numvar: {my_func.numvar}")
#
# y = my_func.func(1, 2)
#
# print(f"y = {y}")
