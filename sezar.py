def sezer_sifrele(metin, kaydirma):
    sifreli_metin = ''
    
    for harf in metin:
        if harf.isalpha():  # Eğer harfse
            base = ord('a') if harf.islower() else ord('A')
            sifreli_metin += chr((ord(harf) - base + kaydirma) % 26 + base)
        else:
            sifreli_metin += harf  # Harf değilse olduğu gibi ekle
            
    return sifreli_metin

# Kullanıcıdan veri al
try:
    metin = input("Şifrelenecek metni girin: ")
    kaydirma = int(input("Kaydırma miktarını girin (örneğin 3): "))
    
    # Şifrele ve sonucu yazdır
    print("Şifreli metin:", sezer_sifrele(metin, kaydirma))

except ValueError:
    print("Geçerli bir sayı girin!")

# Programın bitişini beklemek için
input("Çıkmak için Enter'a basın.")
