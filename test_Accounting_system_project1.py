import pytest
from Accounting_system_project1 import Company, AccountingSystem


def test_class_create_company_usual():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    assert repr(Company1) == f'This is {name}. Paying tax_type:{tax_type}. With income:{income}. With costs:{costs}. With tax:{tax}'


def test_class_create_company_unusual_name():
    name = ""
    tax = "tax scale"
    income = 10000
    costs = 3000
    with pytest.raises(ValueError):
        Company1 = Company(name, tax, income, costs)


def test_class_create_company_unusual_tax():
    name = "IT services"
    tax = "not a tax scale"
    income = 10000
    costs = 3000
    with pytest.raises(ValueError):
        Company1 = Company(name, tax, income, costs)


def test_class_create_company_unusual_income():
    name = "Top IT Services"
    tax = "tax scale"
    income = -10000
    costs = 3000
    with pytest.raises(ValueError):
        Company1 = Company(name, tax, income, costs)


def test_class_create_company_unusual_cost():
    name = "Top IT Services"
    tax = "tax scale"
    income = 10000
    costs = -9999
    with pytest.raises(ValueError):
        Company1 = Company(name, tax, income, costs)

def test_class_company_get():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    assert Company1.name() == name
    assert Company1.tax_type() == tax_type
    assert Company1.income() == income
    assert Company1.costs() == costs
    assert Company1.tax() == tax



def test_class_accounting_system_tax_type_flat_rate_usual():
    name = "Top IT Services"
    tax = "flat rate"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.final_tax(tax, income, costs) == 1330
    





    

