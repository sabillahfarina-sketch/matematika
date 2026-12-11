from django.contrib import admin
from .models import (
    Admin,
    Kelas,
    Siswa,
    Materi,
    Soal,
    Kuis,
    HasilKuis,
    Pengguna,
    MataKuliah,
    Tugas,
    Ujian,
    Penilaian,
    Pengumuman,
    Diskusi,
)


@admin.register(Kelas)
class KelasAdmin(admin.ModelAdmin):
    list_display = ('id_kelas', 'nama_kelas')
    search_fields = ('nama_kelas',)


@admin.register(Siswa)
class SiswaAdmin(admin.ModelAdmin):
    list_display = ('id_siswa', 'nama', 'id_kelas', 'username')
    list_filter = ('id_kelas',)
    search_fields = ('nama', 'username')


@admin.register(Materi)
class MateriAdmin(admin.ModelAdmin):
    list_display = ('id_materi', 'judul', 'id_admin', 'id_siswa')
    search_fields = ('judul',)


@admin.register(Ujian)
class UjianAdmin(admin.ModelAdmin):
    list_display = ('id_ujian', 'judul_ujian', 'tanggal', 'durasi')
    list_filter = ('tanggal',)


# Pendaftaran standar untuk tabel lainnya
admin.site.register(Admin)
admin.site.register(Soal)
admin.site.register(Kuis)
admin.site.register(HasilKuis)
admin.site.register(Pengguna)
admin.site.register(MataKuliah)
admin.site.register(Tugas)
admin.site.register(Penilaian)
admin.site.register(Pengumuman)
admin.site.register(Diskusi)
