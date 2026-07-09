    # JUDUL APLIKASI
print("==========================")
print("KALKULATOR RATA RATA SISWA")
print("==========================")
print()

    # BAGIAN INPUT NAMA & NILAI
nama = input("Tuliskan Nama Siswa : ")
try :
    nilai_ulangan = float(input('Tuliskan Nilai ulangan Siswa : '))
    nilai_tugas = float(input('Tuliskan Nilai Tugas Siswa : '))

    # MENGHITUNG NILAI RATA - RATA
    rata_rata = (nilai_ulangan + nilai_tugas) / 2

    # MENAMPILKAN NILAI RATA - RATA
    print("=====================================================")
    if rata_rata >= 101 :
        print(f'Maaf {nama}, nilai yang dimasukkan hanya bisa dalam skala 0 - 100')
    elif rata_rata >= 75:
        print(f"Selamat {nama}, nilai rata - ratamu adalah {rata_rata}. KAMU DINYATAKAN LULUS")
    else:
        print(f"Maaf {nama}, nilai rata - ratamu adalah {rata_rata}. DENGAN BERAT HATI, KAMU DINYATAKAN TIDAK LULUS")
    print("=====================================================")

    # MENAMPILKAN PERINGATAN NILAI TIDAK VALID
except ValueError:
    print("=====================================================")
    print(f"Maaf {nama}, nilai yang anda masukkan bukan nilai yang valid")
    print("=====================================================")
print()

    # TANDA SELESAI
print("======================================================")
print("PENGECEKAN NILAI RATA - RATA SUDAH SELESAI DENGAN BAIK")
print("======================================================")