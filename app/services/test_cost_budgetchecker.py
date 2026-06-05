# test_code.py

# from cost_tracker import calculate_cost

# print(calculate_cost(100))




# test_budget.py

# from budget_checker import check_budget
from app.services.budget_checker import check_budget

print(
    check_budget(
    
        tenant_id=1,
        request_cost=1
    )
)