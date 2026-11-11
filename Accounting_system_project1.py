
class Company:
    """
    Class Company. Contains attributes:
    :param name: company's name
    :type name: str
    :param tax_type: tax type company is paying
    :type tax_type: str
    :param income: company's income
    :type income: int
    :param cost: company's cost
    :type cost: int
    :param tax_val: amount of tax company has yet to pay
    :type income: int
    """
    def __init__(self, name: String, tax_type: String, income: int , cost: int, tax_val=0):
        if not name or income < 0 or cost < 0:
            raise ValueError
        if tax_type not in ["flat rate", "lump-sum (10%)", "lump-sum (15%)", "lump-sum (17%)", "tax scale"]:
            raise ValueError
        self._name = name
        self._taxation_type = tax_type
        self._income = income
        self._cost = cost
        self._taxation = tax_val

    def name(self):
        return self._name

    def tax_type(self):
        return self._taxation_type
    
    def income(self):
        return self._income

    def costs(self):
        return self._cost

    def tax(self):
        return self._taxation

    def __repr__(self):
        return f'This is {self._name}. Paying tax_type:{self._taxation_type}. With income:{self._income}. With costs:{self._cost}. With tax:{self._taxation}'


class AccountingSystem:

    def __init__(self, all_companies):
        self.all_companies = all_companies

    def final_tax(self, tax: String, income: int, costs: int ) -> int:
        tax_cost = 0
        if tax == "flat rate":
            tax_cost = (income - costs) * 19
            tax_cost = tax_cost // 100
            return tax_cost

    

        

