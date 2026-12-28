from django.db import models


# Tabel Admin
class Admin(models.Model):
    id_admin = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


# Tabel Guru
class Guru(models.Model):
    id_guru = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


# Tabel Kelas
class Kelas(models.Model):
    id_kelas = models.AutoField(primary_key=True)
    nama_kelas = models.CharField(max_length=50)

    def __str__(self):
        return self.nama_kelas


# Tabel Siswa
class Siswa(models.Model):
    id_siswa = models.AutoField(primary_key=True)

    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name='siswa'
    )

    nama = models.CharField(max_length=100)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


# Tabel Materi
class Materi(models.Model):
    id_materi = models.AutoField(primary_key=True)

    id_admin = models.ForeignKey(
        Admin,
        on_delete=models.CASCADE,
        related_name='materi'
    )

    id_siswa = models.ForeignKey(
        Siswa,
        on_delete=models.CASCADE,
        related_name='materi'
    )

    judul = models.CharField(max_length=100)
    isi_materi = models.TextField()
    video_url = models.CharField(max_length=255)

    def __str__(self):
        return self.judul


# Tabel Soal
class Soal(models.Model):
    id_soal = models.AutoField(primary_key=True)

    id_materi = models.ForeignKey(
        Materi,
        on_delete=models.CASCADE,
        related_name='soal'
    )

    pertanyaan = models.TextField()
    pilihan_a = models.CharField(max_length=100)
    pilihan_b = models.CharField(max_length=100)
    pilihan_c = models.CharField(max_length=100)
    pilihan_d = models.CharField(max_length=100)
    jawaban = models.CharField(max_length=10)

    def __str__(self):
        return f"Soal {self.id_soal}"


# Tabel Kuis
class Kuis(models.Model):
    id_kuis = models.AutoField(primary_key=True)

    id_soal = models.ForeignKey(
        Soal,
        on_delete=models.CASCADE,
        related_name='kuis'
    )

    judul_kuis = models.CharField(max_length=100)
    tanggal = models.DateField()
    waktu = models.IntegerField()

    def __str__(self):
        return self.judul_kuis


# Tabel Hasil Kuis
class HasilKuis(models.Model):
    id_hasil = models.AutoField(primary_key=True)

    id_siswa = models.ForeignKey(
        Siswa,
        on_delete=models.CASCADE,
        related_name='hasil_kuis'
    )

    id_kuis = models.ForeignKey(
        Kuis,
        on_delete=models.CASCADE,
        related_name='hasil_kuis'
    )

    nilai = models.IntegerField()
    tanggal = models.DateField()

    def __str__(self):
        return f"Hasil {self.id_hasil}"


# Tabel Pengguna
class Pengguna(models.Model):
    id_pengguna = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


# Tabel Mata Kuliah
class MataKuliah(models.Model):
    id_mata_kuliah = models.AutoField(primary_key=True)
    nama_mk = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_mk


# Tabel Tugas
class Tugas(models.Model):
    id_tugas = models.AutoField(primary_key=True)
    judul_tugas = models.CharField(max_length=100)
    deadline = models.DateField()

    def __str__(self):
        return self.judul_tugas


# Tabel Ujian
class Ujian(models.Model):
    id_ujian = models.AutoField(primary_key=True)
    judul_ujian = models.CharField(max_length=100)
    tanggal = models.DateField()
    durasi = models.IntegerField(help_text="Durasi dalam menit")

    def __str__(self):
        return self.judul_ujian


# Tabel Penilaian
class Penilaian(models.Model):
    id_penilaian = models.AutoField(primary_key=True)

    id_siswa = models.ForeignKey(
        Siswa,
        on_delete=models.CASCADE,
        related_name='penilaian'
    )

    id_ujian = models.ForeignKey(
        Ujian,
        on_delete=models.CASCADE,
        related_name='penilaian'
    )

    nilai = models.IntegerField()

    def __str__(self):
        return f"Penilaian {self.id_penilaian}"


# Tabel Pengumuman
class Pengumuman(models.Model):
    id_pengumuman = models.AutoField(primary_key=True)
    judul = models.CharField(max_length=100)
    tanggal = models.DateField()

    def __str__(self):
        return self.judul


# Tabel Diskusi
class Diskusi(models.Model):
    id_diskusi = models.AutoField(primary_key=True)

    id_pengguna = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name='diskusi'
    )

    pesan = models.TextField()
    tanggal = models.DateField()

    def __str__(self):
        return f"Diskusi {self.id_diskusi}"
