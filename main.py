def get_total_duration(songs): 

    #Listeye eklenen şarkıların süresini hesaplamak için method.

    total_duration = 0      #Toplama yapabilmek için eşiti 0 olan bir değer atıyoruz.
    
    for song in songs:      #songs listesi kadar dönecek ve sıralamayı song değişkenine kaydedecek bir for döngüsü açıyoruz.
        total_duration += song["duration"]      #Şarkı sayısı kadar toplama yapıyoruz.

    return total_duration       #Method sonucunu değişkenin son haliyle döndürüyoruz.

def get_most_played(songs):

    #En fazla dinlenen şarkıyı bulmak için method.

    most_played_song = songs[0]     #Birinci sıradaki şarkıyı en fazla dinlenen şarkı olarak atadık.
    for song in songs:              #Şarkı sayısı kadar karşılaştırma yapmak için for döngüsü başlattık.
        if song["play_count"] > most_played_song["play_count"]:

            #İlk sıradaki şarkı ile ikinci sıradaki şarkı karşılaştırılır ve uzun olan değişkene atanır bu liste boyunca devam eder.

            most_played_song = song

    return most_played_song["name"]        #En uzun şarkının adı döndürülür.

def average_duration(songs):        
    
    #Listenin ortalaması için gerekli method.
    
    total_duration = 0
    
    for song in songs:
        total_duration += song["duration"]

    average = total_duration / len(songs)       #Toplamdan ortalaama çıkarılır.
    return average          #Ortalama döndrülür.

def print_playlist(songs):

    #Birleştirme methodu

    #Diğer methodların sonuçları bir değişkene atanır.
    total_get = get_total_duration(songs)
    most_played_get = get_most_played(songs)
    get_average = average_duration(songs)

    #Liste yansıtılır.
    print("-----PLAYLIST-----")
    for song in songs:      #Şarkı sayısı kadar liste yansıtmak için for döngüsü.
        print(f"Şarkı adı: {song["name"]}, Sanatçı Adı: {song["artist"]}, Şarkı Süresi: {song["duration"]} saniye, Dinlenme Sayısı: {song["play_count"]}")

    print("------------------")
    print(f"Listenin Toplam Süresi: {total_get} saniye")
    print(f"Listede en fazla oynatılan şarkı: {most_played_get}")
    print(f"Ortalama Şarkı Süresi: {get_average}")

def main():

    #Değerler burada girilir. (Ana method)

    songs = [
        {"name": "Sweden", "artist": "C418", "duration": 215, "play_count": 228508711},
        {"name": "Mazeret", "artist": "Westres", "duration": 148, "play_count": 0},
        {"name": "Ele Güne Karşı", "artist": "MFÖ", "duration": 189, "play_count": 50364846},
        {"name": "Bunca Yıl", "artist": "Can Kazaz", "duration": 288, "play_count": 29648561},
        {"name": "Düşler Sokağı", "artist": "Feridun Düzağaç", "duration": 269, "play_count": 33652901},
        ]

    print_playlist(songs)
    
main()      #En son ana method çağırılır.
