import pytest
from Accounting_system_project1 import Company


def test_class_create_company_usual():
    name = "Top IT Services"
    tax = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    assert repr(Company1) == f'This is {name}. Paying tax:{tax}. With income:{income}. With costs:{costs}'


def test_class_create_company_unusual_name():
    name = ""
    tax = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    with pytest.raises(ValueError):
        Company1.get_name()


def test_class_create_company_unusual_tax():
    name = ""
    tax = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    with pytest.raises(ValueError):
        Company1.get_tax()


def test_class_create_company_unusual_income():
    name = ""
    tax = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    with pytest.raises(ValueError):
        Company1.get_income()


def test_class_create_company_unusual_costs():
    name = ""
    tax = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    with pytest.raises(ValueError):
        Company1.get_costs()




def test_class_accounting_system_tax_type_flat_rate_usual():
    name = "Top IT Services"
    tax = "flat rate"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax, income, costs)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.final_tax(tax, income, costs) == 1330
    





    

