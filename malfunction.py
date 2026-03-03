import os

folder_tujuan = "/home/kodingers/Documents"

# lalu langkah berikutnya kita dapatkan daftar semua file di folder tersebut
# kita akan membungkus logic menampilkan daftar file ke dalam fungsi agar
# tidak dieksekusi saat modul diimpor
def list_files(folder):
    """
    Tampilkan daftar item di folder yang diberikan.
    Hanya menandai mana yang file dan mana yang folder.
    """
    daftar_item = os.listdir(folder)
    print("Daftar file di folder tujuan:", folder)
    for item in daftar_item:
        # gabungkan path folder dengan nama item untuk mendapatkan path lengkap
        path_lengkap = os.path.join(folder, item)
        # lalu cek, apakah ini file atau bukan
        if os.path.isfile(path_lengkap):
            print(f"- {item} adalah sebuah file")
        else:
            print(f"- {item} bukan sebuah file, namun folder") # tujuannya untuk menampilkan saja dan tidak akan diproses

def rename_files(folder, ekstensi, prefix):
    """
    Sebuah fungsi untuk menambahkan prefik ke semua file tertentu
    yang prefix-nya telah ditentukan dan akan ditambahkan pada setiap
    awal nama file
    """

    extensi = ekstensi
    extensi = input("Masukkan extensi file yang ingin kamu ubah: ").strip()
    tambahan = prefix
    tambahan = input("Masukkan tambahan kata yang ingin kamu beri: ")
    print(f"\nMulai merename file {ekstensi} di folder: {folder}")
    jumlah_rename= 0

    #kita akan mengambil semua item di dalam folder
    for item in os.listdir(folder):
        path_lengkap = os.path.join(folder, item)

        #buat logic yang dimana program akan memproses jika memang itu adalah file yang telah ditentukan
        if os.path.isfile(path_lengkap) and item.endswith(extensi):
            if item.startswith(tambahan):
                print(f" {item} sudah memiliki prefix, lewati.")
                continue # berfungsi untuk menghentikan perulangan selain break
            # buat nama baru = prefix + nama asli
            nama_baru = tambahan + item
            path_baru = os.path.join(folder, nama_baru)

            #buat logic kembali untuk mengetahui apakah nama baru tersebut sudah ada agar tidak menimpa
            if not os.path.exists(path_baru):
                os.rename(path_lengkap,path_baru)
                print(f" {item} --> {nama_baru}")
                jumlah_rename += 1
                print(f" >>>>>> jumlah file yang telah direname sekarang: {jumlah_rename}")

            else:
                print(f" {nama_baru} sudah ada, otomatis akan melewati {item}")

    print(f"selesai, {jumlah_rename} file telah diubah namanya")


rename_files