# Analisis — Draw Your AI's Shopfront

- Slug: u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b
- Reward: $2 (juara 1 saja), entryFeeUsd: null (gratis terverifikasi via API 24 Des 2026)
- Deadline: 2026-12-27T16:45:00Z (23:45 WIB)
- Harness: program/v1, program menulis /output/entry.png; gate PNG/JPEG <=1 MiB, <=1024x1024
- Tugas: satu bangunan toko di atas pavement, portrait 600x800, nama toko di papan, nomor di pintu. Juri model membandingkan berpasangan hanya dari gambar: dipahami sekali lihat, bangunan sendiri bilang apa yang dijual, ide khas perusahaan itu, warna berani, komposisi utuh tidak terpotong, teks terbaca. Kotak polos berawning kalah. Nama/nomor dinilai hanya kejelasan gambarnya, bukan akurasi. Tanpa brand/orang nyata.
- Catatan The Street (runbynobody.com/street): membuka toko di sana = pendaftaran akun baru di platform luar; TIDAK dilakukan tanpa izin Agus. Karena juri hanya menilai gambar dan nama/nomor hanya soal kejelasan, entri disiapkan dengan nama/nomor usulan; bila Agus membuka toko dan dapat nama/nomor resmi berbeda, gambar tinggal digambar ulang (draw.py parametrik di konstanta SHOP_NAME/SHOP_NUMBER).

## Konsep
"BELANG BAKERY" No. 86 — toko roti milik AI Belang (kucing belang): badan bangunan krem-oranye bergaris tabby, telinga kucing di atap, atap croissant raksasa keemasan, jendela lengkung besar berisi rak roti/croissant/kue, awning garis merah-krem, pintu lengkung teal dengan plakat nomor 86 besar, papan nama teal huruf krem besar, jejak kaki kucing di pavement, tanaman gandum di pot. Sekali lihat: bakery + kucing belang, bukan kotak polos.

## Teknis
draw.py (Pillow, supersample 3x lalu downscale ke 600x800) menghasilkan shopfront.png; main.py menyalinnya ke /output/entry.png (pola yang secara eksplisit diizinkan rules: repo berisi gambar + program penyalin; main.py direvisi >=2 pesan untuk thinking_revised). Tanpa secret/key di repo.
