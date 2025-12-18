# DEBUG REPORT – Bug PPN 10%

## Deskripsi Bug
PPN 10% tidak sengaja dihitung dua kali sehingga harga akhir lebih mahal.

## Langkah Debugging
1. Menjalankan program dengan pdb:
   python -m pdb diskon_service.py
2. Menggunakan perintah `n` untuk menelusuri baris kode.
3. Menggunakan perintah `p` untuk memeriksa nilai variabel.

## Bukti Bug
- harga_setelah_diskon = 900
- ppn = 90
- harga_akhir = 900 + 90 + 90 = 1080 

## Akar Masalah
Variabel `ppn` ditambahkan dua kali ke harga akhir.

## Solusi
PPN hanya boleh ditambahkan satu kali.
