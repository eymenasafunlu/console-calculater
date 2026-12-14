sayi1 = int(input("Birinci sayıyı girin: "))
sayi2 = int(input("İkinci sayıyı girin: "))
istenilenişlem = input("İstenilen işlemi girin (+, -, *, /) ")
if istenilenişlem == "+":
    print(sayi1 + sayi2)
elif istenilenişlem == "-":
    print(sayi1 - sayi2)
elif istenilenişlem == "*":
    print(sayi1 * sayi2)
elif istenilenişlem == "/":
    print(sayi1 / sayi2)