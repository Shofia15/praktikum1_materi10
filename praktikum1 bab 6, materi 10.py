# class node Bagian ini digunakan untuk membuat struktur dasar dari sebuah objek (bisa berupa berkas atau folder).
class Node: # Membuat cetakan (blueprint) bernama Node.
    def __init__(self, name, type): # Fungsi khusus (inisialisasi) saat objek baru dibuat.
        self. name = name # name Menyimpan nama dari berkas atau folder.
        self. type = type # "file" atau "folder"
        self. children =[] # tempat menyimpan daftar berkas/folder yang ada di dalam folder ini(berupa lis kosong).
        
#(def display_filesystem)Fungsi rekursif ini digunakan untuk mencetak isi sistem berkas ke layar komputer dengan format berundak (indendasi).        
def display_filesystem(root, level=0): # display_filesystem(root, level=0): Menerima objek utama (root) dan tingkatan kedalamannya (level).
    print(" " * level +"-"+ root.name + " (" + root.type + ")") # Mencetak spasi sesuai tingkat kedalaman, diikuti nama dan tipe objek.
    for child in root.children: # for child in root.children: Melakukan perulangan untuk memeriksa setiap anak/isi di dalam folder tersebut.
        display_filesystem(child, level + 1) #display_filesystem(child, level + 1) Memanggil dirinya sendiri (rekursi) untuk menampilkan isi dari sub-folder dengan menambah kedalaman (level + 1).

#contoh pengguna
root = Node("root", "folder") # root = Node("root", "folder") Membuat folder utama bernama "root".
folder1 = Node("folder1", "folder") # folder1 = Node("folder1", "folder") Membuat folder baru bernama "folder1".
file1 = Node ("file1.txt", "file") # file1 = Node("file1.txt", "file") Membuat berkas bernama "file1.txt".
file2 = Node ("file2.txt", "file") # file2 = Node("file2.txt", "file") Membuat berkas bernama "file2.txt".

root.children.append(folder1) # root.children.append(folder1) Memasukkan folder1 ke dalam folder root.
root.children.append(file1) # root.children.append(file1) Memasukkan file1.txt ke dalam folder root.
folder1.children.append(file2) # folder1.children.append(file2) Memasukkan file2.txt ke dalam folder1.

display_filesystem(root) # display_filesystem(root) Memulai proses cetak dari folder paling atas (root).Hasil keluaran (output) dari kode ini
