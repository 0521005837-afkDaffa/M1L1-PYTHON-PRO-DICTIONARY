meme_dict = {
            "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
            "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
            "ROFL": "tanggapan terhadap lelucon",
            "SHEESH": "sedikit ketidaksetujuan ",
            "AGGRO": "untuk menjadi agresif/marah",
            "SIGMA":"Orang yang dilihat ber aura(ber Kharisma)",
            "AURA" :"Kharisma seseorang",
            "IDK" :"Singkatan dari I don't Know atau AKU tidak tau"
            }

word = input("Ketik kata Gen alpha yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")

if word in meme_dict.keys():
    print("arti dari",word,"adalah",meme_dict[word])
else:
    print("Kata itu tidak tersedia di kamus")
