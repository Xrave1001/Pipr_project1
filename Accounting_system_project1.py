
class Company:
    def __init__(self, name: String, tax: String, income: int , cost: int ) :
        self.name = name
        self.income = income
        self.cost = cost
        self.taxation_type = tax
        self.taxation = 0
    def __repr__(self):
        return f'This is {self.name}. Paying tax:{self.taxation_type}. With income:{self.income}. With costs:{self.cost}'


class AccountingSystem:

    def __init__(self, all_companies):
        self.all_companies = all_companies

    def final_tax(self, tax: String, income: int, costs: int ) -> int:
        tax_cost = 0
        if tax == "flat rate":
            tax_cost = (income - costs) * 19
            tax_cost = tax_cost // 100
            #wynik w groszach
            return tax_cost

    

        

