# def calculate_cost(tokens):
#     return tokens * 0.000001


# app/services/cost_tracker.py

def calculate_cost(tokens: int):
    return round(tokens * 0.000002, 6)





# def calculate_cost(tokens):

#     COST_PER_TOKEN = 0.000001

#     return round(
#         tokens * COST_PER_TOKEN,
#         6
#     )