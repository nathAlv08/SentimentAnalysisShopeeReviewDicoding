from google_play_scraper import Sort, reviews
import pandas as pd
import numpy as np

APP_ID = 'com.shopee.id'  # ID aplikasi Shopee
BAHASA = 'id'             # Bahasa Indonesia
NEGARA = 'id'             # Negara Indonesia
JUMLAH_TARGET = 16000     # Jumlah data yang diambil

print(f"Mulai scraping {JUMLAH_TARGET} ulasan dari {APP_ID}...")

result, continuation_token = reviews(
    APP_ID,
    lang=BAHASA,
    country=NEGARA,
    sort=Sort.NEWEST,      
    count=JUMLAH_TARGET, 
    filter_score_with=None 
)

df = pd.DataFrame(np.array(result).tolist())

df = df[['content', 'score']]

print(f"Berhasil mendapatkan {len(df)} data.")

nama_file = 'shopee_reviews_mentah.csv'
df.to_csv(nama_file, index=False)
print(f"Data disimpan ke {nama_file}")