#program perhitunggan jagi karyawan pt.dingin damai
print("=== program hitung gaji karyawan pt dingin damai===")

#gaji pokok tetap
gaji_pokok = 300000

#input data karyawan
nama = input("masukan nama karyawan:")
golongan = int(input("masukan golongan(1)/2/3):"))
pendidikan = input("masukan pendidikan (sma/d1/d3/s1):")
jam_kerja = int(input("masukan jumlah jam kerja hari ini:"))

#---tunjanggan jabatan---
if golongan == 1: 
    persen_jabatan = 0.05
elif golongan == 2:
    persen_jabatan = 0.10
elif golongan == 3:
    persen_jabatan = 0.15
else:
    persen_jabatan = 0
    print("gelombang tidak valid!")
tunjanggan_jabatan = persen_jabatan * gaji_pokok

#--- tunjangan pendidikan ---
if pendidikan == "sma":
    persen_pendidikan = 0.025
elif pendidikan == "d1":
    persen_pendidikan = 0.05
elif pendidikan == "d3":
    persen_pendidikan = 0.20
elif pendidikan == "s1":
    persen_pendidikan = 0.30

else:
    persen_pendidikan = 0
    print("pendidikan tidak valid!")
tunjanggan_pendidikan = persen_pendidikan * gaji_pokok

#--- honor lembur ---
#--- jam kerja normal = 8 jam
if jam_kerja > 8:
    lembur = (jam_kerja -8) *3500
else:
    lembur = 0

# --- total gaji ---
total_gaji = gaji_pokok + tunjanggan_jabatan + tunjanggan_pendidikan + lembur

# --- OUTPUT HASIL ---
print("\n=== rincian gaji karyawan ===")
print(f"nama karyawan           :{nama}")
print(f"golongan                :{golongan} ")
print(f"PENDIDIKAN              :{pendidikan} ")
print(f"jumlah jam kerja        :{jam_kerja}")
print(f"gaji pokok              :rp {gaji_pokok:,.0f}")
print(f"tunjangan jabatan       :rp {tunjanggan_jabatan:,.0f}")
print(F"tunjangan pendidikan    :rp {tunjanggan_pendidikan:,.0f}")
print(f"honor lembur            :rp {lembur:,.0f}")
print(F"----------------------------")
print(f"total gaji di terima    :rp {total_gaji:,.0f}")
print("=============================")
