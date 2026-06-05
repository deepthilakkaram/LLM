# def budget_available(
#     tenant_budget,
#     current_spend
# ):
#     return current_spend < tenant_budget

# from db.crud import get_tenant

# def check_budget(tenant_id):

#     tenant = get_tenant(tenant_id)

#     if tenant is None:
#         return False

#     return budget_available(
#         tenant.budget,
#         tenant.spent
#     )
    





from app.db.crud import get_tenant

def budget_available(
    tenant_budget,
    current_spend,
    request_cost
):
    return (current_spend + request_cost) <= tenant_budget


def check_budget(
    tenant_id,
    request_cost
):

    tenant = get_tenant(tenant_id)

    if tenant is None:
        return False

    return budget_available(
        tenant.budget,
        tenant.spent,
        request_cost
    )