# Format Waktu (Tanggal, bulan, tahun) | (Jam, Menit, Detik)
import datetime
import random
now = datetime.datetime.now()

print('\n+--------------------+-------------+--------------------+')
print(f"| {now.strftime('%d-%m-%Y')}         |FOTOC0PY ZANS|           {now.strftime('%H:%M:%S')} |")
print('+--------------------+-------------+--------------------+')
print('| DAFTAR     :')
# Harga Fotocopy
fotokopi_hitam_putih            = 200
pencetakan_dokumen_berwarna     = 2000
penjilidan                      = 7000
map_dokumen                     = 2000
diskon = 10

# Display Daftar Harga Fotocopy
print("| Harga Fotokopi Hitam Putih", f"Rp. {fotokopi_hitam_putih:,}".replace(",", "."))
print("| Harga Pencetakan Dokumen Berwarna", f"Rp. {pencetakan_dokumen_berwarna:,}".replace(",", "."))
print("| Harga Penjilidan", f"Rp. {penjilidan:,}".replace(",", "."))
print("| Harga Map", f"Rp. {map_dokumen:,}".replace(",", "."))

print('+--------------------------------------------------------')
print('| JUMLAH     :')
# Jumlah
jumlah_fotokopi_hitam_putih = int(input('| Masukkan Jumlah Fotokopi Hitam Putih : ')) #40
jumlah_pencetakan_dokumen_berwarna = int(input('| Masukkan Jumlah Pencetakan Berwarna : ')) #20
jumlah_penjilidan = int(input('| Masukkan Jumlah Penjilidan : ')) #5
jumlah_map_dokumen = int(input('| Masukkan Jumlah Map : ')) #1

print('+--------------------------------------------------------')
print('| HARGA      :')
# Pendapatan Harian dan Format Rp.
pendapatan_fotokopi = fotokopi_hitam_putih * jumlah_fotokopi_hitam_putih
pendapatan_dokumen = pencetakan_dokumen_berwarna * jumlah_pencetakan_dokumen_berwarna
pendapatan_jilid = penjilidan * jumlah_penjilidan
pendapatan_map = map_dokumen * jumlah_map_dokumen

hasil_pendapatan_fotokopi = f"{pendapatan_fotokopi:,}".replace(",", ".")
hasil_pendapatan_dokumen = f"{pendapatan_dokumen:,}".replace(",", ".")
hasil_pendapatan_jilid = f"{pendapatan_jilid:,}".replace(",", ".")
hasil_pendapatan_map = f"{pendapatan_map:,}".replace(",", ".")

# Harga Belanja Awal
harga_awal = pendapatan_fotokopi + pendapatan_dokumen + pendapatan_jilid
hasil_harga_awal = f"{harga_awal:,}".replace(",", ".")

# Diskon 10% dan Format Rp.
gabungan_pendapatan = pendapatan_fotokopi + pendapatan_dokumen + pendapatan_jilid
diskon_gabungan = gabungan_pendapatan * 90/100
akhir = diskon_gabungan + map_dokumen

hasil_diskon_belanja = f"{akhir:,.0f}".replace(",", ".")
hasil_diskon_belanja_gabungan = f"{diskon_gabungan:,.0f}".replace(",", ".")

# =================================================================================== #
print('| Total Fotokopi Hitam Putih        ', f"Rp. {hasil_pendapatan_fotokopi}", f"  x {jumlah_fotokopi_hitam_putih}")
print('| Total Pencetakan Dokumen Berwarna ', f"Rp. {hasil_pendapatan_dokumen}",  f" x {jumlah_pencetakan_dokumen_berwarna}")
print('| Total Penjlidan Dokumen           ', f"Rp. {hasil_pendapatan_jilid}",    f" x {jumlah_penjilidan}")
print('| Total Map Dokumen                 ', f"Rp. {hasil_pendapatan_map}",      f"  x {jumlah_map_dokumen}")

print('+--------------------------------------------------------')
# Tampilan Diskon 10%
print('| Harga Awal     :', f"Rp. {hasil_harga_awal}")
print('| DISKON         :', f"{diskon}%")
print('| SETELAH DISKON :', f"Rp. {hasil_diskon_belanja_gabungan}")
print('| Map            :', f"Rp. {map_dokumen:,.0f}".replace(",", "."))
print('+--------------------------------------------------------')
print('| Harga Akhir:')
# Hasil Akhir dari Belanja 
print('| Total Keseluruhan Belanja', f"Rp. {hasil_diskon_belanja}")
# Selesai
print('+--------------------------------------------------------\n')