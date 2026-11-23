import pytest
from Accounting_system_project1 import (
    Company,
    AccountingSystem,
    Negative_Money,
    Not_a_tax_type,
    Empty_name,
    Company_not_found,
    Same_company
)


def test_class_create_company_usual():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax_type, income, costs)
    assert repr(Company1) == (
        f'This is {name}.'
        f'Paying tax_type:{tax_type}.'
        f'With income:{income}.'
        f'With costs:{costs}.'
    )


def test_class_create_company_empty_name():
    with pytest.raises(Empty_name):
        Company("", "tax scale", 10000, 3000)


def test_class_create_company_negative_tax():
    with pytest.raises(Not_a_tax_type):
        Company("IT services", "not a tax scale", 10000, 3000)


def test_class_create_company_negative_income():
    with pytest.raises(Negative_Money):
        Company("Top IT Services", "tax scale", -10000,  3000)


def test_class_create_company_negative_costs():
    with pytest.raises(Negative_Money):
        Company("Top IT Services", "tax scale", 10000, -9999)


def test_class_create_company_zero_costs_income():
    Company1 = Company("Top IT Services", "tax scale", 0, 0)
    assert Company1.name() == "Top IT Services"
    assert Company1.tax_type() == "tax scale"
    assert Company1.income() == 0
    assert Company1.costs() == 0


def test_class_company_get():
    name = "Top IT Services"
    tax_type = "tax scale"
    income = 10000
    costs = 3000
    Company1 = Company(name, tax_type, income, costs)
    assert Company1.name() == name
    assert Company1.tax_type() == tax_type
    assert Company1.income() == income
    assert Company1.costs() == costs


def test_class_company_update_typical():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000,)

    Company1.tax_type_update(new_tax_type="flat rate")
    assert Company1.tax_type() == "flat rate"
    Company1.income_update(new_income=20)
    assert Company1.income() == 20
    Company1.costs_update(new_costs=30)
    assert Company1.costs() == 30


def test_class_company_update_not_typical_tax_type():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000,)
    with pytest.raises(Not_a_tax_type):
        Company1.tax_type_update(new_tax_type="not a tax type")


def test_class_company_update_negative_income():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000)
    with pytest.raises(Negative_Money):
        Company1.income_update(new_income=-300)


def test_class_company_update_negative_costs():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000)
    with pytest.raises(Negative_Money):
        Company1.costs_update(new_costs=-300)


def test_class_company_update_zero_income():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000)
    Company1.income_update(new_income=0)
    assert Company1.income() == 0


def test_class_company_update_zero_costs():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000)
    Company1.costs_update(new_costs=0)
    assert Company1.costs() == 0


def test_class_company_same():
    Company1 = Company("Top IT Services", "tax scale", 10000, 3000)
    Company2 = Company1.Same()
    assert not Company1 == Company2
    assert repr(Company1) == repr(Company2)


def test_class_accounting_system_create_usual():
    Company1 = Company("Top IT Services", "flat rate", 1000, 0)
    Company2 = Company("Private School", "flat rate", 1000, 0)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert not my_account_sys.all_companies() == [Company1, Company2]
    assert repr(my_account_sys.all_companies()[0]) == (
        f'This is {"Top IT Services"}.'
        f'Paying tax_type:{"flat rate"}.'
        f'With income:{1000}.'
        f'With costs:{0}.'
    )
    assert repr(my_account_sys.all_companies()[1]) == (
            f'This is {"Private School"}.'
            f'Paying tax_type:{"flat rate"}.'
            f'With income:{1000}.'
            f'With costs:{0}.'
        )


def test_class_accounting_system_create_no_access():
    Company1 = Company("Top IT Services", "flat rate", 1000, 0)
    Company2 = Company("Private School", "flat rate", 1000, 0)
    my_account_sys = AccountingSystem([Company1, Company2])
    Company1.income_update(0)
    assert repr(my_account_sys.all_companies()[0]) == (
                f'This is {"Top IT Services"}.'
                f'Paying tax_type:{"flat rate"}.'
                f'With income:{1000}.'
                f'With costs:{0}.'
        )

    assert repr(my_account_sys.all_companies()[1]) == (
               f'This is {"Private School"}.'
               f'Paying tax_type:{"flat rate"}.'
               f'With income:{1000}.'
               f'With costs:{0}.'
        )


def test_class_accounting_system_get_all_companies_copy():
    Company1 = Company("Top IT Services", "flat rate", 1000, 0)
    my_account_sys = AccountingSystem([Company1])
    my_account_sys.all_companies().append("trash")
    assert "trash" not in my_account_sys.all_companies()


def test_class_accounting_system_create_no_company():
    my_account_sys = AccountingSystem()
    assert my_account_sys.all_companies() == []


def test_class_accounting_system_create_with_same_company():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    with pytest.raises(Same_company):
        AccountingSystem([Company1, Company1, Company1])


def test_class_accounting_system_add_company_usual():
    Company1 = Company("Top IT Services", "flat rate", 1000, 0)
    Company2 = Company("Private School", "flat rate", 1000, 0)
    my_account_sys = AccountingSystem([Company1])
    my_account_sys.add_company(Company2)
    assert repr(my_account_sys.all_companies()[0]) == (
                    f'This is {"Top IT Services"}.'
                    f'Paying tax_type:{"flat rate"}.'
                    f'With income:{1000}.'
                    f'With costs:{0}.'
            )

    assert repr(my_account_sys.all_companies()[1]) == (
                   f'This is {"Private School"}.'
                   f'Paying tax_type:{"flat rate"}.'
                   f'With income:{1000}.'
                   f'With costs:{0}.'
            )


def test_class_accounting_system_add_empty_company():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    with pytest.raises(Empty_name):
        my_account_sys.add_company(None)


def test_class_accounting_system_add_company_no_edit():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    Company1.costs_update(0)
    assert not my_account_sys.all_companies() == [Company1]


def test_class_accounting_system_add_same_company():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    with pytest.raises(Same_company):
        my_account_sys.add_company(Company1)


def test_class_accounting_system_invalid_name_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 32000000, 20000000)
    my_account_sys = AccountingSystem([Company1])
    with pytest.raises(Company_not_found):
        my_account_sys.invoice("Foo Bar Baz")


def test_class_accounting_system_tax_type_flat_rate_clean_count_tax():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 1330
    # 10 000 - 3000 = 7000, 7000 * 19% = 1330


def test_class_accounting_system_tax_type_flat_rate_not_clean_count_tax():
    Company1 = Company("Top IT Services", "flat rate", 120, 100)
    Company2 = Company("Private School", "flat rate", 112, 100)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.count_tax("Top IT Services") == 4
    # 120 - 100 = 20, 20*0,19=3,8
    # first decimal place (counting in gr) is rounded up
    # 3,8 ~ 4
    assert my_account_sys.count_tax("Private School") == 2
    # 112 - 100 = 12, 12 * 0,19 = 2,28
    # rounding down 2,28 ~ 2


def test_class_accounting_system_tax_type_flat_rate_costs_greater_count_tax():
    Company1 = Company("Top IT Services", "flat rate", 100, 500)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 0
    # costs > income, company cannot pay tax


def test_class_accounting_system_tax_type_flat_rate_edge_case_count_tax():
    Company1 = Company("Top IT Services", "flat rate", 150, 100)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 10
    # 150 - 50,  50 * 0,19 = 9,5
    # rounding up = 10


def test_class_accounting_system_tax_type_flat_rate_zero_count_tax():
    Company1 = Company("Top IT Services", "flat rate", 100, 100)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 0


def test_class_accounting_system_tax_type_tax_scale_zero_bel_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 100, 100)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 0
    # <=120 000 00: below


def test_class_accounting_system_tax_type_tax_scale_clean_bel_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 7000000, 1000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 360000
    # 70 00000 - 10 00000 = 60 00000
    # <=120 000 00: below
    # 60 00000 * 0,12 - 360000 = 360000


def test_class_accounting_system_tax_type_tax_scale_notclean_bel_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 13437152, 10000000)
    Company2 = Company("Private School", "tax scale", 13768932, 10000000)
    Company3 = Company("Foo Bar", "tax scale", 10000000, 1111112)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.count_tax("Top IT Services") == 52458
    # <=120 000 00: below,
    # 34 37152 * 0,12 = 412458,24 round down,
    # 412458-360000 = 52458
    assert my_account_sys.count_tax("Private School") == 92272
    # <=120 000 00
    # 3 768 932 * 0,12 = 452271,84, round up
    # 452272 - 360000 = 92272
    assert my_account_sys.count_tax("Foo Bar") == 706667
    # 10 000 000 - 1 111 112 = 8 888 888
    # <=120 000 00
    # 8 888 888 * 0,12 = 10 66 666,56
    # round up
    # 10 66 667 - 36 00 00 = 706667


def test_class_accounting_system_tax_type_tax_scale_zero_bel_count_tax2():
    Company1 = Company("Top IT Services", "tax scale", 22000000, 10000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 1080000
    # 22000000 - 10000000 = 120 000 00
    # 120 000 00 * 12% - 3600 = 1 080 000


def test_class_accounting_system_tax_type_tax_scale_costs_greater_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 1, 10000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 0


def test_class_accounting_system_tax_type_tax_scale_clean_above_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 15000000, 2000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.count_tax("Top IT Services") == 1400000
    # 150 000 00 - 20 000 00 = 130 000 00
    # 120 000 00 <above
    # 130 000 00 - 120 00000 = 10 00 00
    # 100000 * 32% = 3200 320000+1080000=1400000


def test_class_accounting_system_tax_type_tax_scale_notclean_above_count_tax():
    Company1 = Company("Top IT Services", "tax scale", 42000099, 10000000)
    Company2 = Company("Private School", "tax scale", 42000032, 10000000)
    Company3 = Company("Foo Bar", "tax scale", 12000034, 1)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.count_tax("Top IT Services") == 7480032
    # 120 000 00 <above
    # 200 00099 * 0,32 = 64 00031,68
    # round up
    # 64 0032 + 108 00 00 = 74 80032
    assert my_account_sys.count_tax("Private School") == 7480010
    # 120 000 00 <above
    # 200 00032 * 0,32 = 64 00010,24
    # round down
    # 64 0010 + 108 00 00 = 74 80010
    assert my_account_sys.count_tax("Foo Bar") == 1080011
    # 120 000 00 <above
    # 12000034 - 120 000 00 - 1 = 33
    # 33 * 32% = 10,56
    # round up
    # 108 00 + 11 = 108 00 11


def test_class_acc_sys_tax_lump_sum_clean_count_tax():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 32000000, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 150000, 20000000)
    Company3 = Company("Restaurant", "lump-sum (17%)", 170000, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.count_tax("Top IT Services") == 3200000
    assert my_account_sys.count_tax("Foo Bar Baz") == 22500
    assert my_account_sys.count_tax("Restaurant") == 28900


def test_class_acc_sys_tax_lump_sum_notclean_count_tax():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 15045, 20000000)
    Company3 = Company("Restaurant", "lump-sum (17%)", 17017, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.count_tax("Top IT Services") == 11
    # 111 * 10% = 011,1 round down = 11
    assert my_account_sys.count_tax("Foo Bar Baz") == 2257
    # 15045 * 15% = 2256,75 round up = 2257
    assert my_account_sys.count_tax("Restaurant") == 2893
    # 17017 * 17 % = 2892,89 round up 2893


def test_class_acc_sys_tax_lump_sum_notclean_edge_case_count_tax():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 5, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 3330, 20000000)
    Company3 = Company("Restaurant", "lump-sum (17%)", 250, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.count_tax("Top IT Services") == 1
    # 5 * 10% = 000,5 round up = 1
    assert my_account_sys.count_tax("Foo Bar Baz") == 500
    # 3330 * 15% = 499,5 round up = 500
    assert my_account_sys.count_tax("Restaurant") == 43
    # 25 * 17 % = 042,5 round up 43


def test_class_acc_sys_tax_lump_sum_zero_count_tax():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 0, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 0, 20000000)
    Company3 = Company("Restaurant", "lump-sum (17%)", 0, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.count_tax("Top IT Services") == 0
    assert my_account_sys.count_tax("Foo Bar Baz") == 0
    assert my_account_sys.count_tax("Restaurant") == 0


expected = "| Company's name | Income | Costs | Tax Type | Tax due |\n"


def test_class_accounting_system_tax_type_flat_rate_clean_invoice():
    Company1 = Company("Top IT Services", "flat rate", 10000, 3000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == (
        expected + "| Top IT Services | 100.00 | 30.00 | flat rate | 13.30 |"
    )


def test_class_accounting_system_tax_type_flat_rate_not_clean_invoice1():
    Company1 = Company("Top IT Services", "flat rate", 120, 100)
    Company2 = Company("Private School", "flat rate", 1000, 300)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == (
        expected + "| Top IT Services | 1.20 | 1.00 | flat rate | 0.04 |"
    )
    # rounding up 20*0,19=3,8 - first dec (counting in gr) place is rounded up


def test_class_accounting_system_tax_type_tax_scale_notclean_bel_invoice():
    Company1 = Company("Top IT Services", "tax scale", 13437152, 10000000)
    Company2 = Company("Private School", "tax scale", 13768932, 10000000)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == expected + (
         "| Top IT Services | 134371.52 | 100000.00 | tax scale | 524.58 |"
    )
    # 34 371,52 * 0,12 = 4124,5824 <below, round down, 4124,58-3600 = 524,58
    assert my_account_sys.invoice("Private School") == expected + (
        "| Private School | 137689.32 | 100000.00 | tax scale | 922.72 |"
    )
    # 37 689 * 0,12 = 4522,7184 <below, round up 4522,72 - 3600 = 922,72


def test_class_acc_sys_tax_lump_sum_notclean_inovice():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 15045, 20000000)
    Company3 = Company("Restaurant", "lump-sum (17%)", 17017, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2, Company3])
    assert my_account_sys.invoice("Top IT Services") == expected + (
        "| Top IT Services | 1.11 | 200000.00 | lump-sum (10%) | 0.11 |"
        )
    # 1,11 * 10% = 0,111 round down = 0,11
    assert my_account_sys.invoice("Foo Bar Baz") == expected + (
        "| Foo Bar Baz | 150.45 | 200000.00 | lump-sum (15%) | 22.57 |"
            )
    # 150,45 * 15% = 22,5675 round up = 22,57
    assert my_account_sys.invoice("Restaurant") == expected + (
        "| Restaurant | 170.17 | 200000.00 | lump-sum (17%) | 28.93 |"
            )
    # 170,17 * 17 % = 28,9289 round up 28,93


def test_class_accounting_system_tax_type_tax_scale_notclean_above_invoice():
    Company1 = Company("Top IT Services", "tax scale", 42000099, 10000000)
    Company2 = Company("Private School", "tax scale", 42000032, 10000000)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == expected + (
         "| Top IT Services | 420000.99 | 100000.00 | tax scale | 74800.32 |"
    )
    # 200 000,99 * 0,32 = 64 000,3168 >above, round up
    # 64 00,32 + 108 00 = 74 800,32

    assert my_account_sys.invoice("Private School") == expected + (
         "| Private School | 420000.32 | 100000.00 | tax scale | 74800.10 |"
        )
    # 200 000,32 * 0,32 = 64 000,1024 >above, round down
    # 64 00,10 + 108 00 = 74 800,10


def test_class_acc_sys_update_usual():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 15045, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == expected + (
         "| Top IT Services | 1.11 | 200000.00 | lump-sum (10%) | 0.11 |"
             )
    my_account_sys.update(
        "Top IT Services",
        tax_type="tax scale",
        income=42000099,
        costs=10000000
        )
    assert my_account_sys.invoice("Top IT Services") == expected + (
         "| Top IT Services | 420000.99 | 100000.00 | tax scale | 74800.32 |"
                )
    # 200 000,99 * 0,32 = 64 000,3168 >above, round up
    # 64 00,32 + 108 00 = 74 800,32
    assert my_account_sys.invoice("Foo Bar Baz") == expected + (
            "| Foo Bar Baz | 150.45 | 200000.00 | lump-sum (15%) | 22.57 |"
                )
    my_account_sys.update(
        "Foo Bar Baz",
        tax_type="flat rate",
        income=120,
        costs=100
        )
    assert my_account_sys.invoice("Foo Bar Baz") == expected + (
             "| Foo Bar Baz | 1.20 | 1.00 | flat rate | 0.04 |"
                 )


def test_class_acc_sys_update_not_all_changed():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    Company2 = Company("Foo Bar Baz", "lump-sum (15%)", 15045, 20000000)
    my_account_sys = AccountingSystem([Company1, Company2])
    assert my_account_sys.invoice("Top IT Services") == expected + (
        "| Top IT Services | 1.11 | 200000.00 | lump-sum (10%) | 0.11 |"
    )
    my_account_sys.update("Top IT Services", income=4200, costs=1000)
    assert my_account_sys.invoice("Top IT Services") == expected + (
            "| Top IT Services | 42.00 | 10.00 | lump-sum (10%) | 4.20 |"
        )

    assert my_account_sys.invoice("Foo Bar Baz") == expected + (
        "| Foo Bar Baz | 150.45 | 200000.00 | lump-sum (15%) | 22.57 |"
    )
    my_account_sys.update("Foo Bar Baz", tax_type="lump-sum (10%)", costs=1000)
    assert my_account_sys.invoice("Foo Bar Baz") == expected + (
                "| Foo Bar Baz | 150.45 | 10.00 | lump-sum (10%) | 15.05 |"
            )
    # 15.45* 1510% - 15,045 round up 15,05


def test_class_acc_sys_update_income_less_costs():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == expected + (
            "| Top IT Services | 1.11 | 200000.00 | lump-sum (10%) | 0.11 |"
        )
    my_account_sys.update("Top IT Services", tax_type="tax scale")
    assert my_account_sys.invoice("Top IT Services") == expected + (
        "| Top IT Services | 1.11 | 200000.00 | tax scale | 0.00 |"
    )


def test_class_acc_sys_update_ass_zero():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    my_account_sys = AccountingSystem([Company1])
    assert my_account_sys.invoice("Top IT Services") == expected + (
            "| Top IT Services | 1.11 | 200000.00 | lump-sum (10%) | 0.11 |"
            )
    my_account_sys.update("Top IT Services", income=0)
    assert my_account_sys.invoice("Top IT Services") == expected + (
            "| Top IT Services | 0.00 | 200000.00 | lump-sum (10%) | 0.00 |"
        )


def test_class_acc_sys_update_invalid_data():
    Company1 = Company("Top IT Services", "lump-sum (10%)", 111, 20000000)
    my_account_sys = AccountingSystem([Company1])
    with pytest.raises(Company_not_found):
        my_account_sys.update("", income=4200)
    with pytest.raises(Negative_Money):
        my_account_sys.update("Top IT Services", income=-200)
    with pytest.raises(Not_a_tax_type):
        my_account_sys.update("Top IT Services", tax_type="not a tax type")
    with pytest.raises(Negative_Money):
        my_account_sys.update("Top IT Services", costs=-100)


def test_class_acc_sys_repr():
    Company1 = Company("Top IT Services", "flat rate", 120, 100)
    Company2 = Company("Private Hospital", "tax scale", 13437152, 10000000)
    Company3 = Company("Building company", "tax scale", 42000099, 10000000)
    Company4 = Company("Supermarket", "lump-sum (10%)", 111, 20000000)
    Company5 = Company("Foo Bar Baz", "lump-sum (15%)", 15045, 20000000)
    Company6 = Company("Restaurant", "lump-sum (17%)", 17017, 20000000)
    my_account_sys = AccountingSystem([
        Company1,
        Company2,
        Company3,
        Company4,
        Company5,
        Company6
        ])
    assert repr(my_account_sys) == (
        "| Company name | Taxation Form | Tax Due |\n"
        "| Top IT Services | flat rate | 0.04 |\n"
        "| Private Hospital | tax scale | 524.58 |\n"
        "| Building company | tax scale | 74800.32 |\n"
        "| Supermarket | lump-sum (10%) | 0.11 |\n"
        "| Foo Bar Baz | lump-sum (15%) | 22.57 |\n"
        "| Restaurant | lump-sum (17%) | 28.93 |\n"
    )
