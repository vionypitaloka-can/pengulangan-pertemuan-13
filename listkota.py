listkota = [
    'jakarta', 'bandung', 'surabaya', 'medan', 'yogyakarta', 'semarang',
    'makassar', 'palembang', 'denpasar', 'malang', 'padang', 'pontianak',
]
kotaYangDicari = input("Masukkan nama kota yang dicari: ")
for i, kota in enumerate(listkota):
    # kita ubah katanya ke loqwercase
    # menjadi case insensitive
 if kota.lower() == kotaYangDicari.lower():
    print('kota yang anda cari berada pada indeks',i)
    break
else:
    print('maaf, yang anda cari tidak ada')