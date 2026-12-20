isimler = []
numaralar = []

while True:
    print("\n1. Kişi ekle  2. Rehberi göster  3. Kişi ara  4. Kişi sil  0. Çıkış")
    secim = input("Seçim: ")

    if secim == "1":
        isim = input("İsim: ")
        numara = input("Numara: ")
        isimler.append(isim)
        numaralar.append(numara)
        print("Kişi eklendi!")

    elif secim == "2":
        if len(isimler) == 0:
            print("Rehber boş.")
        for i in range(len(isimler)):
            print(i + 1, "-", isimler[i], ":", numaralar[i])

    elif secim == "3":
        aranan = input("Aranacak isim: ").lower()
        bulundu = False
        for i in range(len(isimler)):
            if aranan in isimler[i].lower():
                print(isimler[i], ":", numaralar[i])
                bulundu = True
        if not bulundu:
            print("Kişi bulunamadı.")

    elif secim == "4":
        silinecek = input("Silinecek isim: ")
        if silinecek in isimler:
            sira = isimler.index(silinecek)
            isimler.pop(sira)
            numaralar.pop(sira)
            print("Kişi silindi.")
        else:
            print("Böyle bir kişi yok.")

    elif secim == "0":
        print("Görüşmek üzere!")
        break