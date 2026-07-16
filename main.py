from pembersihan import bersihkan_data
from inventori import bina_inventori
from inventori import kemaskini_stok
from cadangan import analisis_genre
from pesanan import proses_pesanan


data_mentah = " b016:pEmOdElAn dAtA:62.50:9 , b017:jArInGaN kOmPuTeR:54.00:3 , b018:kEsElAmAtAn dAtA:58.80:0 "

data_bersih = bersihkan_data(data_mentah)

inventori = bina_inventori(data_bersih)

print("=== Inventori Asal ===")

for key, value in inventori.items():
    print(key, ":", value)

kemaskini_stok(
    inventori,
    "B017",
    10
)

print("\n=== Inventori Selepas Tambah Stok ===")

for key, value in inventori.items():
    print(key, ":", value)

genre_haziq = {
    "Teknologi",
    "Sains",
    "Biografi",
    "Fiksyen"
}

genre_siti = {
    "Masakan",
    "Sains",
    "Novel",
    "Teknologi",
    "Kesihatan"
}

genre_sama, genre_haziq_sahaja, semua_genre = analisis_genre(
    genre_haziq,
    genre_siti
)

pesanan = [
    "B016",
    "B018",
    "B016",
    "B999"
]

inventori, jumlah_bil, buku_gagal = proses_pesanan(
    inventori,
    pesanan
)

print("\n=== Inventori Akhir ===")

for key, value in inventori.items():
    print(key, ":", value)

print("\n=== Analisis Genre ===")
print("Genre yang sama :", genre_sama)
print("Genre Haziq sahaja :", genre_haziq_sahaja)
print("Semua genre :", semua_genre)

print("\nJumlah Bil : RM {:.2f}".format(jumlah_bil))

print("Buku Gagal Dibeli :", buku_gagal)