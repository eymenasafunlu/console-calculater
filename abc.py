import random
while True:
    rasgelesayı = random.randint(1, 100)
    print("1 ile 100 arasında bir sayı tuttum. Tahmin etmeye çalışın!")
    while True:
        kullanıcı_tahmin = int(input("1 ile 100 arasında bir sayı tahmin edin: "))
        if kullanıcı_tahmin < rasgelesayı:
            print("Daha büyük bir sayı tahmin edin.")
        elif kullanıcı_tahmin > rasgelesayı:
            print("Daha küçük bir sayı tahmin edin.")
        else:
            print("Tebrikler! Doğru tahmin ettiniz.")   
            break