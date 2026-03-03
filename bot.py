# kita akan membuat sebuah program yang bernama bot.py

#import terlebih dahulu modul yang dibutuhkan

import os # os = operating system yang artinya library ini berfungsi sebagai alat untuk kita berinteraksi dengan sistem operasi.
import requests # requests adalah library yang digunakan untuk melakukan permintaan HTTP, seperti GET atau POST, ke server web.
# tentukan folder yang akan kita urus
# ganti path ini sesuai dengan folder yang ingin kamu urus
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


def rename_files(folder, ekstensi=".jpeg", prefix="(gambar_kucing) "):
    """
    Sebuah fungsi untuk menambahkan prefik ke semua file tertentu
    yang prefix-nya telah ditentukan dan akan ditambahkan pada setiap
    awal nama file
    """
    print(f"\nMulai merename file {ekstensi} di folder: {folder}")
    jumlah_rename= 0

    #kita akan mengambil semua item di dalam folder
    for item in os.listdir(folder):
        path_lengkap = os.path.join(folder, item)

        #buat logic yang dimana program akan memproses jika memang itu adalah file yang telah ditentukan
        if os.path.isfile(path_lengkap) and item.endswith(ekstensi):
            if item.startswith(prefix):
                print(f" {item} sudah memiliki prefix, lewati.")
                continue # berfungsi untuk menghentikan perulangan selain break
            # buat nama baru = prefix + nama asli
            nama_baru = prefix + item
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

def remove_substring(folder, ekstensi, substring):
    """
    Mengahapus sebagian string dalam file secara otomatis guna meningkatkan
    efisiensi pengerjaan
    """
    print(f"\n Mulai menghapus substring {substring} dari file {ekstensi} di folder: {folder}")
    jumlah_berhasil = 0
    jumlah_gagal = 0
    jumlah_dilewati = 0

    for item in os.listdir(folder):
        path_lengkap = os.path.join(folder, item)

        # buat logika yang otomatis melewati jika bukan file atau ekstensi yang dimaksud
        if not os.path.isfile(path_lengkap):
            continue
        if not item.endswith(ekstensi):
            continue

        # buat logika untuk memisahkan nama dan ekstensi
        nama, ext = os.path.splitext(item)

        # logika yang menyatakan jika substring tidak ada di dalam nama, maka lewati
        if substring not in nama:
            jumlah_dilewati += 1
            continue

        # logika untuk mengahapus semua kemunculan substring
        nama_baru = nama.replace(substring, "")

        # logika untuk mengecek apakah hasil penghapusan menghasilkan nama kosong
        if nama_baru == "":
            print(f" {item}: setelah dihapus nama menjadi kosong, tidak aman, lewati.")
            jumlah_dilewati+= 1
            continue

        # logika untuk mengecek apakah nama tidak berubah
        if nama_baru == nama:
            print(f" {item}: Penghapusan tidak mengubah nama, lewati.")
            jumlah_dilewati+= 1
            continue

        # buat logika untuk menggabungkan ekstensi
        nama_file_baru = nama_baru + ext
        path_baru = os.path.join(folder, nama_file_baru)

        # buat logika untuk mengecek apakah perubahan dengan nama baru sudah ada
        if os.path.exists(path_baru):
            print(f" gagal, {nama_file_baru} sudah ada, tidak dapat menghapus dari {item}")
            jumlah_gagal+= 1
            continue

        # selanjutnya buat fungsi rename
        os.rename(path_lengkap, path_baru)
        print(f"berhasil diubah {item} ---> ke {nama_file_baru}")
        jumlah_berhasil+= 1
    print(f"\nSelesai, berhasil: {jumlah_berhasil}, gagal: {jumlah_gagal}, Dilewati: {jumlah_dilewati}")

def download_file(url, folder, nama_file=None):
    """
    fungsi untuk mendownload file dari url tertentu
    lalu menyimpannya ke folder yang telah ditentukan
    dengan nama file yang bisa kita tentukan atau mengikuti nama asli dari url
    """
    # buat logic dimana jika nama file tidak dibeerikan maka akan diambiil dari bagian akhir url
    if nama_file is None:
        nama_file = url.split("/")[-1]
        # bersihkan jika ada query string "?" di url
        if "?" in nama_file:
            nama_file = nama_file.split("?")[0]
    # buat path lengkap untuk menyimpan file
    path_file = os.path.join(folder, nama_file)
    print(f"mulai mengunduh {url}........")

    try:
        #kirim permintaan GET ke url
        response = requests.get(url, stream=True)

        #lalu cek apakah permintaan berhasil
        if response.status_code == 200:
            # buka file untuk menulis dalam mode binary
            with open(path_file, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print(f"file berhasil disimpan sebagai: {nama_file}")
            return True
        else:
            print(f"Gagal mengunduh, kode status: {response.status_code}")
            return False
    except Exception as e:
        print(f"Terjadi kesalahan dalam mengunduh: {e}")
        return False
    
def download_from_list(folder, file_list):
    """
    fungsi yang ditujukan untuk mendownload URL secara bersamaan dengan
    membacanya dari file berekstensi .txt
    """
    print(f"\nMembaca daftar URL dari: {file_list}")

    # buat logika untuk mengetahui apakah file URL tersebut ada atau tidak
    if not os.path.isabs(file_list):
        # coba di folder tujuan
        candidate = os.path.join(folder, file_list)
        if os.path.isfile(candidate):
            file_list = candidate
        else:
            # coba di direktori kerja/current working
            if not os.path.isfile(file_list):
                print(f"File {file_list} tidak ditemukan di folder tujuan maupun direktori kerja")
                return
    else:
        # jika path absoulute, langsung cek
        if not os.path.isfile(file_list):
            print(f"File {file_list} tidak ditemukan")
            return
    
    # buat logika untuk program membaca baris dari file url dan menghapus spasi diawal/akhir dan baris kosong
    with open(file_list, 'r') as f:
        urls = f.readlines()

    urls = [url.strip() for url in urls if url.strip()]

    if not urls:
        print("Tidak ada url yang ditemukan dalam file")
        return
    
    print(f"Ditemukan {len(urls)}URL. memulai proses pengunduhan...")
    berhasil = 0
    gagal = 0

    for i, url in enumerate(urls, start=1):
        print(f"\n[{i}/{len(urls)}] mengunduh: {url}")

        status = download_file(url,folder,nama_file=None)

        if status:
            berhasil+= 1
        else:
            gagal+= 1

def rename_all_files(folder, prefix):
    """
    fungsi untuk menambahkan prefix disetiap file yang dipilih dalam folder tanpa
    terikat oleh ekstensi
    """
    print(f"\nMulai merename semua file di folder: {folder}")
    jumlah_rename = 0

    for item in os.listdir(folder):
        path_lengkap = os.path.join(folder, item)

        # logika untuk program mengeksekusi file biasa bukan folder
        if os.path.isfile(path_lengkap):
            if item.startswith(prefix):
                print(f" {item} sudah memiliki prefix, lewati")
                continue
            nama_baru = prefix + item
            path_baru = os.path.join(folder, nama_baru)

        # logika untuk mengecek konflik nama
            if not os.path.exists(path_baru):
                os.rename(path_lengkap, path_baru)
                print(f" {item} --> {nama_baru}")
                jumlah_rename+= 1
            else:
                print(f" {nama_baru} sudah ada, lewati {item}")

    print(f" Selesai, {jumlah_rename} file telah diubah namanya")

# langkah terakhir kita akan gabungkan semua fungsi yang telah dibuat menjadi menu interaktif 

def main():
    print("================================")
    print("Selamat datang di program bot.py!")
    print("================================")

    # tentukan folder target (bisa diubah sesuai keinginan)
    # Pengguna bisa memasukkan:
    # - kosong -> gunakan `folder_tujuan` default
    # - nama folder seperti "Downloads" atau "Documents" -> dicari di direktori home
    # - path relatif atau absolut
    user_input = input(f"Masukkan folder yang ingin anda tuju (default: {folder_tujuan}): ").strip()
    if user_input == "":
        direktori = folder_tujuan
    else:
        # perluas ~ jika ada
        candidate = os.path.expanduser(user_input)
        # jika bukan path absolut, coba cari di home terlebih dahulu
        if not os.path.isabs(candidate):
            home_candidate = os.path.join(os.path.expanduser("~"), candidate)
            if os.path.isdir(home_candidate):
                direktori = home_candidate
            else:
                cwd_candidate = os.path.join(os.getcwd(), user_input)
                if os.path.isdir(cwd_candidate):
                    direktori = cwd_candidate
                else:
                    # gunakan apa yang pengguna masukkan (mungkin relatif dari cwd)
                    direktori = candidate
        else:
            direktori = candidate

    # pastikan folder tersebut memang ada
    if not os.path.isdir(direktori):
        print(f"Folder tidak ditemukan: {direktori}. program berhenti")
        return
    # tampilkan daftar file di folder yang dipilih
    list_files(direktori)
    
    while True:
        print("\n Silahkan Pilih menu yang sesuai")
        print("1. Rename file berekstensi .txt dengan prefix yang telah ditentukan")
        print("2. Download file dari URL yang kamu punya")
        print("3. Rename file sesuai dengan ekstensi dan prefix yang kamu inginkan")
        print("4. Hapus kata tertentu dari file yang dipilih")
        print("5. Download otomatis url dalam file yang dipilih")
        print("6. Merename semua file yanga ada didalam folder")
        print("7. keluar")

        pilihan = input("Masukkan pilihan (harap masukkan angka): ").strip()

        if pilihan == "1":
            rename_files(direktori, ekstensi=".jpeg", prefix="[gambar_kucing]")
        elif pilihan == "2":
            link_tujuan = input("Masukkan link yang kamu punya disini: ").strip()
            if link_tujuan:
                nama = input("Masukkan nama file yang kamu inginkan: ").strip()
                if nama == "":
                    nama = None
                    download_file(link_tujuan, direktori, nama)
                else:
                    download_file(link_tujuan, direktori, nama)
            else:
                print("URL tidak boleh kosong")

        elif pilihan == "3":
            ekstensi = input("Masukkan ekstensi yang ingin kamu cari: ").strip()

            if not ekstensi:
                print("Ekstensi tidak boleh kosong")
                continue

            if not ekstensi.startswith("."):
                ekstensi = "." + ekstensi
                print(f"Ekstensi disesuaikan menjadi {ekstensi}")

            prefix = input("Masukkan prefix yang ingin ditambahkan: ").strip()

            if prefix == "":
                print("Prefix tidak boleh kosong")
                continue
            rename_files(direktori, ekstensi=ekstensi, prefix=prefix )

        elif pilihan == "4":
            # buat fitur hapus substring
            ekstensi = input("Masukkan ekstensi file(contoh: .txt): ").strip()

            if not ekstensi:
                print('Ekstensi tidak boleh kosong.')
                continue
            if not ekstensi.startswith("."):
                ekstensi = "." + ekstensi
                print(f"ekstensi disesuaikan menjadi: {ekstensi}")

            substring = input("Masukkan kata/substring yang ingin dihapus: ")
            if not substring:
                print("Substring tidak boleh kosong")
                continue
            remove_substring(direktori, ekstensi, substring)

        elif pilihan == "5":
            file_list = input("Masukkan nama file .txt yang berisi baris URL: ").strip()

            if file_list:
                download_from_list(direktori, file_list)
            else:
                print('Nama file tidak boleh kosong..')

        elif pilihan == "6":
            prefix = input("Masukkan prefix yang ingin anda tambahkan pada file: ").strip()

            if prefix == "":
                print("Prefix tidak boleh kosong")
                continue
            rename_all_files(direktori, prefix)

        elif pilihan == "7":
            print("Terima kasih telah mengunakan bot kami")
            break
        else:
            print("maaf, yang kamu masukkan tidak valid. mohon ulangi kembali!!!")

if __name__ == "__main__":
    main()