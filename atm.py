atmiçindepara = int(input("ATM'de bulunan para miktarını girin: "))
while True:
    işlem = input("Yapmak istediğiniz işlemi seçin (1: Para Çekme, 2: Para Yatırma, 3: Bakiye Sorgulama, 4: Çıkış): ")
    if işlem == "1":
        çekilecek_miktar = int(input("Çekmek istediğiniz miktarı girin: "))
        if çekilecek_miktar <= atmiçindepara:
            atmiçindepara -= çekilecek_miktar
            print(f"{çekilecek_miktar} TL çekildi. Kalan bakiye: {atmiçindepara} TL")
        else:
            print("Yetersiz bakiye.")
    elif işlem == "2":
        yatırılacak_miktar = int(input("Yatırmak istediğiniz miktarı girin: "))
        atmiçindepara += yatırılacak_miktar
        print(f"{yatırılacak_miktar} TL yatırıldı. Yeni bakiye: {atmiçindepara} TL")
    elif işlem == "3":
        print(f"ATM'de bulunan bakiye: {atmiçindepara} TL")
    elif işlem == "4":
        print("Çıkış yapılıyor...")
        break
    else:
        print("Geçersiz işlem seçimi. Lütfen tekrar deneyin.")























        