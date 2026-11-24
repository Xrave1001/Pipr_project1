# PROJEKT PIPR 1

## 1 Opis projektu
Program służy do prowadzenia biura księgowości. Pozwala on na:
-dodawanie firm do biura księgowości 
-tworzenie prostych faktur dla danej firmy
-tworzenie nowych faktur dla danej firmy
-wyświetlanie całego zestawienia firm

## 2 Opis uruchomienia
Właściwy program dla użytkownika znajduję się w pliku main. Należy uruchomić program w wersji Python 3.14.4 oraz zaimportować biblioteke pytest do pliku test_Accounting_system_project1.py

## 3 Sposób użycia
1. Należy wprowadzić bazową liczbę firm jakie chcemy dodać do naszego biura.
2. Wprowadzić dane dla poszczególnej firmy (kwoty pieniężnę mają być podawane w groszach)
3. Są 4 funkcje do wyboru 
- 1 - dodawanie firmy, należy podać wtedy jej nazwe i dane 
- 2 - drukowanie faktury, należy podać nazwę firmy 
- 3 - drukowanie zestawienia wszystkich firm
- 4 - aktualizowanie danych wybranej firmy
Program działa w pętli więc można dowolnie z niego korzystać
W przypadku wprowadzenia nieprawidłowych danych program poprosi o ponowne wprowadzenie prawidłowych wartości

Enter number of companies:
1
Name of company:
Foo Bar 
Tax type of company:
flat rate
Enter income of company:
100000
Enter costs of company:
3000 
What do you want to do:
enter 1 to add Company
enter 2 to print an invoice
enter 3 to print all companies
enter 4 to update company
1
Name of company:
IT SERVICES 
Tax type of company:
tax scale
Enter income of company:
10000
Enter costs of company:
300 
What do you want to do:
enter 1 to add Company
enter 2 to print an invoice
enter 3 to print all companies
enter 4 to update company
2
Enter a name of company:
Foo Bar
| Company's name | Income | Costs | Tax Type | Tax due |
| Foo Bar | 1000.00 | 30.00 | flat rate | 184.30 |
What do you want to do:
enter 1 to add Company
enter 2 to print an invoice
enter 3 to print all companies
enter 4 to update company
4
Name of company:
Foo Bar
Tax type of company (press enter to skip):
lump-sum (10%)  
Enter income of company (press enter to skip):
300000000
Enter costs of company (press enter to skip):
9000
What do you want to do:
enter 1 to add Company
enter 2 to print an invoice
enter 3 to print all companies
enter 4 to update company
3
| Company name | Taxation Form | Tax Due |
| Foo Bar | lump-sum (10%) | 300000.00 |
| IT SERVICES | tax scale | 0.00 |

## 4 Struktura rozwiązania

Rozwiązanie składa się z dwóch głównych klas.

Klasa Company, która odpowiada za agregowanie obiektów w postaci firm. Zawiera atrybuty takie jak:

-nazwa (identyfikator wybranej firmy)

-typ podatku w jakim się rozlicza

-przychód

-wydatki

Ma ona podstawowe metody pozwalające zmienić te atrybuty (poza nazwą) oraz zwracające je.

Klasa AccountingSystem natomiast przyjmuje listę składającą się z klas Company. 
WAŻNE: klasa AccountingSystem nie trzyma samych firm, ale tworzy wewnątrz siebie kopie wprowadzczonych obiektów klasy Company

Zawiera ona najważniejsze metody jak:

-all_companies - zwraca listę (kopię) wszystkich firm

-add_company - pozwala na dodanie firmy

-_final_tax - zasadniczo rozpatruje rożne przypadki podatku i je liczy

-_find_company - znajduję firmę po imieniu i zwraca referencje do niej

-invoice - drukuje fakturę

-update - pozwala na zmianę danych firmy wewnątrz klasy AccountingSystem
WAŻNE - metoda ta zmienia KOPIĘ wewnątrz klasy AccountingSystem, nie obiekt który został oryginalnie wprowadzony

- __repr__ - tekstowa reprezentacja klasy AccountingSystem

## 5 Przyjęte założenia

Firmy są jednoznacznie identyfikowane przez nazwę. Nie mogą się ich nazwy powtarzać oraz nie mogą zostać zmienione.

Dochód ujemny oznacza zasadniczo, że firma nie ma za co zapłacić podatku, zatem dla wszystkich przypadków przyjęto, że podatek wtedy wynosi 0.

Kwoty zgodnie jak to jest liczone w księgowości są zaokrąglane do 3. miejsca po przecinku licząc w złotówkach, czyli 10,333 zł to 10,33 zł, a 10,206 to 10,21 zł. Ponadto 10,205 też jest zaokrąglane w górę, czyli 10,21.

Użytkownik do stworzenia firmy i zmiany jej parametrów podaje:
nazwę jako tekst
przychód jako liczbę całkowitą
wydatki jako liczbę całkowitą

W klasie AccountingSystem znajdują się tylko kopię obiektów klasy Company

## 6 Uproszczenia względem rzeczywistych przepisów

1.Nie jest doliczany podatek VAT.
2.Pominiętę zostały wszelkie składki - w rzeczywistości przedsiębiorcy często muszą płacić składki ZUS.
3.Pominięte zostały ulgi, które można odliczać od podatku.
4.Różne rodzaje kosztów uzyskania przychodu – nie każdy wydatek można automatycznie zaliczyć do kosztów podatkowych.
5.Zaliczki na podatek – przedsiębiorcy w rzeczywistości zazwyczaj wpłacają zaliczki na podatek w trakcie roku, a następnie rozliczają je w zeznaniu rocznym, w programie są liczone jednarazowo.
6.Strata podatkowa – w rzeczywistych rozliczeniach stratę z działalności można, na określonych zasadach i w kolejnych latach, odliczać od dochodu, program tego nie uwzględnia.
7.Jedna stawka ryczałtu dla całej firmy.



