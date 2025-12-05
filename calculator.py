def calculate_simple_interest(principal, rate, time) -> float:
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    return principal * rate * time / 100

def calculate_compound_interest(principal, rate, time, n=1):
    if not isinstance(n, int) or n < 0:
        raise ValueError("n должен быть неотрицательным целым числом")
    return principal * (1 + rate/(100*n))**(n*time)

def calculate_tax(amount, tax_rate):
    if not 0 <= tax_rate <= 100:
        raise ValueError("Налог должен быть в пределе от 0 до 100")
    return amount * tax_rate / 100