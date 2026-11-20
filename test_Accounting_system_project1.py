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
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.20 | 1.00 | flat rate | 0.04 |"
    )
    # rounding up 20*0,19=3,8 - first dec (counting in gr) place is rounded up


def test_class_accounting_system_tax_type_flat_rate_not_clean_invoice2():
    Company1 = Company("Top IT Services", "flat rate", 112, 100)
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.12 | 1.00 | flat rate | 0.02 |"
    )
    # rounding down 12 * 0,19 = 2,28 - round down 


def test_class_accounting_system_tax_type_flat_rate_costs_greater_invoice2():
    Company1 = Company("Top IT Services", "flat rate", 100, 200)
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.00 | 2.00 | flat rate | 0.00 |"
    )
    # costs > income, company cannot pay tax


def test_class_accounting_system_tax_type_flat_rate_edge_case_invoice():
    Company1 = Company("Top IT Services", "flat rate", 150, 100)
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.50 | 1.00 | flat rate | 0.10 |"
    )
        # rounding up 50 * 0,19 = 9,5


def test_class_accounting_system_tax_type_tax_scale_bel_3600_invoice():
    Company1 = Company("Top IT Services", "flat rate", 100, 100)
    Company2 = Company("Private School", "flat rate", 100, 100)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 1.00 | 1.00 | flat rate | 0.00 |"
    )
    assert my_account_sys.invoice("Private School") == (
         "| Company's name | Income | Costs | Tax Type | Tax due |\n"
         "| Private School | 1.00 | 1.00 | flat rate | 0.00 |"
    )


def test_class_accounting_system_tax_type_tax_scale_clean_bel_invoice():
    Company1 = Company("Top IT Services", "tax scale", 7000000, 1000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 70000.00 | 10000.00 | tax scale | 3600.00 |"
    )
    # 60 000 * 0,12 - 3600 = 3600

def test_class_accounting_system_tax_type_tax_scale_notclean_bel_invoice():
    Company1 = Company("Top IT Services", "tax scale", 13437152, 10000000)
    Company2 = Company("Private School", "tax scale", 13768932, 10000000)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 134371.52 | 100000.00 | tax scale | 524.58 |"
    )
    # 34 371,52 * 0,12 = 4124,5824 <below, round down, 4124,58-3600 = 524,58
    assert my_account_sys.invoice("Private School") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Private School | 137689.32 | 100000.00 | tax scale | 922.72 |"
    )
    # 37 689 * 0,12 = 4522,7184 <below, round up 4522,72 - 3600 = 922,72

def test_class_accounting_system_tax_type_flat_rate_zero_invoice2():
    Company1 = Company("Top IT Services", "tax scale", 13437152, 10000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 134371.52 | 100000.00 | tax scale | 524.58 |"
        )


def test_class_accounting_system_tax_type_tax_scale_zero_invoice():
    Company1 = Company("Top IT Services", "tax scale", 13000000, 10000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 130000.00 | 100000.00 | tax scale | 0.00 |"
    )


def test_class_accounting_system_tax_type_tax_scale_clean_above_invoice2():
    Company1 = Company("Top IT Services", "tax scale", 15000000, 2000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 150000.00 | 20000.00 | tax scale | 14000.00 |"
    )
    # 150k - 20k = 130 000 > above, 130k - 120k = 10, 10 * 32% = 3200 3200+10800=14000


def test_class_accounting_system_tax_type_tax_scale_notclean_above_invoice():
    Company1 = Company("Top IT Services", "tax scale", 42000099, 10000000)
    Company2 = Company("Private School", "tax scale", 42000032, 10000000)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 420000.99 | 100000.00 | tax scale | 74800.32 |"
    )
    # 200 000,99 * 0,32 = 64 000,3168 >above, round up 64 00,32 + 108 00 = 74 800,32

    assert my_account_sys.invoice("Private School") == (
            "| Company's name | Income | Costs | Tax Type | Tax due |\n"
            "| Private School | 420000.32 | 100000.00 | tax scale | 74800.10 |"
        )
    # 200 000,32 * 0,32 = 64 000,1024 >above, round down 64 00,10 + 108 00 = 74 800,10

def test_class_accounting_system_tax_type_scale_120k_invoice():
    Company1 = Company("Top IT Services", "tax scale", 32000000, 20000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == ( 
        "| Company's name | Income | Costs | Tax Type | Tax due |\n"
        "| Top IT Services | 320000.00 | 200000.00 | tax scale | 10800.00 |"
    )
    # 120 000 *0,12 = 14 400 , 14 400 - 3600 = 10 800

def test_class_accounting_system_invalid_name_invoice():
    Company1 = Company("Top IT Services", "tax scale", 32000000, 20000000)
    my_account_sys = AccountingSystem([Company1])
    with pytest.raises(ValueError):
        my_account_sys.invoice("Foo Bar Baz")


    

