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
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    with pytest.raises(ValueError):
        Company1 = Company(name, tax_type, income, costs)


def test_class_create_company_unusual_tax():
    name = "IT services"
    tax_type = "not a tax scale"
    income = 10000
    costs = 3000
    with pytest.raises(ValueError):
        Company1 = Company(name, tax_type, income, costs)


def test_class_create_company_unusual_income():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = -10000
    costs = 3000
    with pytest.raises(ValueError):
        Company1 = Company(name, tax_type, income, costs)


def test_class_create_company_unusual_cost():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = -9999
    with pytest.raises(ValueError):
        Company1 = Company(name, tax_type, income, costs)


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


def test_class_company_update_typical():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)

    Company1.name_update(new_name="Bank")
    assert Company1.name() == "Bank"

    Company1.tax_type_update(new_tax_type="flat rate")
    assert Company1.tax_type() == "flat rate"

    Company1.income_update(new_income=20)
    assert Company1.income() == 20

    Company1.costs_update(new_costs=30)
    assert Company1.costs() == 30

    Company1.tax_update(new_tax=100)
    assert Company1.tax() == 100

def test_class_company_update_not_typical_name():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    with pytest.raises(ValueError):
        Company1.name_update(new_name="")


def test_class_company_update_not_typical_tax_type():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    with pytest.raises(ValueError):
        Company1.tax_type_update(new_tax_type="not a tax type")
    
def test_class_company_update_not_typical_income():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    with pytest.raises(ValueError):
        Company1.income_update(new_income=-300)
    
def test_class_company_update_not_typical_costs():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    with pytest.raises(ValueError):
        Company1.costs_update(new_costs=-300)
    
def test_class_company_update_not_typical_tax():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    tax = 1000
    Company1 = Company(name, tax_type, income, costs, tax)
    with pytest.raises(ValueError):
        Company1.tax_update(new_tax=-300)

def test_class_accounting_system_create_usual():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.all_companies() == [Company1, Company2]

def test_class_accounting_system_create_no_company():
    my_account_sys = AccountingSystem()
    assert my_account_sys.all_companies() == []

def test_class_accounting_system_create_with_same_company():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    with pytest.raises(ValueError):
        my_account_sys = AccountingSystem([Company1, Company1, Company1])

def test_class_accounting_system_add_company_usual():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1])
    my_account_sys.add_company(Company2)
    assert my_account_sys.all_companies() == [Company1, Company2]

def test_class_accounting_system_add_empty_company():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    with pytest.raises(ValueError):
        my_account_sys.add_company(None)

def test_class_accounting_system_tax_type_flat_rate_clean_invoice():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 100.00 | 30.00 | flat rate | 13.30 |"
    )


def test_class_accounting_system_tax_type_flat_rate_not_clean_invoice1():
    Company1 = Company("Top IT Services", "flat rate", 120, 100)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.20 | 1.00 | flat rate | 0.04 |"
    )
    # rounding up 20*0,19=3,8 - first dec (counting in gr) place is rounded up


def test_class_accounting_system_tax_type_flat_rate_not_clean_invoice2():
    Company1 = Company("Top IT Services", "flat rate", 112, 100)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.12 | 1.00 | flat rate | 0.02 |"
    )
    # rounding down 12 * 0,19 = 2,28 - round down 


def test_class_accounting_system_tax_type_flat_rate_costs_greater_invoice2():
    Company1 = Company("Top IT Services", "flat rate", 100, 200)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.00 | 2.00 | flat rate | 0.00 |"
    )
    # costs > income, company cannot pay tax

def test_class_accounting_system_tax_type_flat_rate_zero_invoice2():
    Company1 = Company("Top IT Services", "flat rate", 100, 100)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.00 | 1.00 | flat rate | 0.00 |"
    )



    
# def test_class_accounting_system_tax_type_flat_rate_edge_case():
#     Company1 = Company("Top IT Services", "flat rate", 150, 100)
#     my_account_sys = AccountingSystem([Company1])
#     assert my_account_sys._final_tax("flat rate", 150, 100) == 10 
#     # rounding up 50 * 0,19 = 9,5


    





    

