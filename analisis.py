import pandas as pd
import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

NAMA_FILE = 'game_details.csv'
KOLOM_TEKS = 'game_name'
KOLOM_KATEGORI = 'genre'

def bersihkan_teks(text):
    if not isinstance(text, str):
        return []
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    words = text.split()
    cleaned_words = [word for word in words if word not in ENGLISH_STOP_WORDS]
    return cleaned_words

try:
    df = pd.read_csv(NAMA_FILE)
    df.dropna(subset=[KOLOM_TEKS, KOLOM_KATEGORI], inplace=True)
    df['cleaned_words'] = df[KOLOM_TEKS].apply(bersihkan_teks)

    for kategori in sorted(df[KOLOM_KATEGORI].unique()):
        print(f"----- Kategori: {kategori} -----")
        
        semua_kata_per_kategori = []
        for daftar_kata in df[df[KOLOM_KATEGORI] == kategori]['cleaned_words']:
            semua_kata_per_kategori.extend(daftar_kata)
            
        frekuensi_kata = {}
        for kata in semua_kata_per_kategori:
            if kata in frekuensi_kata:
                frekuensi_kata[kata] += 1
            else:
                frekuensi_kata[kata] = 1
                
        if not frekuensi_kata:
            print("- Tidak ada kata yang bisa dianalisis.\n")
            continue

        kata_terurut = sorted(frekuensi_kata.items(), key=lambda item: item[1], reverse=True)
        
        jumlah_tampil = min(10, len(kata_terurut))

        for i in range(jumlah_tampil):
            kata = kata_terurut[i][0]
            jumlah = kata_terurut[i][1]
            print(f"- {kata}: {jumlah} kali")
        print("\n")

except Exception as e:
    print(f"Terjadi Error: {e}")