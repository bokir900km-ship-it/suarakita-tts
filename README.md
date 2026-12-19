# SuaraKita — Android Web App

Aplikasi TTS bahasa Indonesia yang dapat dibuka dari Chrome Android dan ditambahkan ke layar utama.

## Deploy gratis melalui Render (langsung dari HP)

1. Buat akun GitHub dan Render, lalu masuk ke keduanya.
2. Buat repository GitHub baru bernama `suarakita-tts`.
3. Unggah semua isi folder ZIP ini ke repository (jangan unggah file ZIP-nya saja).
4. Buka Render Dashboard, pilih **New → Web Service**.
5. Hubungkan repository `suarakita-tts`.
6. Atur:
   - Runtime: Python
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - Instance Type: **Free**
7. Tekan **Create Web Service** dan tunggu proses deploy selesai.
8. Buka URL `https://...onrender.com` yang diberikan Render di Chrome Android.

## Pasang seperti aplikasi

Setelah URL aktif dan dibuka di Chrome, buka menu ⋮ lalu pilih **Tambahkan ke layar utama** atau **Install app** jika tersedia.

## Catatan penting

- Hosting gratis Render akan tidur setelah sekitar 15 menit tanpa trafik. Saat dibuka lagi, perlu menunggu proses bangun sekitar satu menit.
- Paket gratis dapat berubah dan memiliki batas penggunaan. Jangan memasukkan narasi pribadi/sensitif karena teks dikirim ke layanan TTS eksternal.
- Suara menggunakan layanan Edge TTS melalui koneksi internet. Ketersediaan dan ketentuan layanan pihak ketiga dapat berubah.
- Suara pria: `id-ID-ArdiNeural`; suara wanita: `id-ID-GadisNeural`.
- Pilihan tipe dan vibe mengatur kecepatan serta tinggi nada; bukan jaminan emosi akting.
- Satu proses dibatasi 12.000 karakter agar lebih andal. Narasi yang lebih panjang dapat dibagi menjadi beberapa bagian.
- MP3 diunduh melalui browser ke folder Downloads. Browser/Android menentukan lokasi akhir penyimpanan.
