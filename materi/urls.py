from django.urls import path
from . import views

urlpatterns = [
    # Kelas
    path('kelas/', views.KelasList.as_view(), name='kelas-list'),
    path('kelas/<int:id_kelas>/', views.KelasDetail.as_view(), name='kelas-detail'),

    # User (Link Bruno) & Pengguna (Link Lama)
    path('user/', views.PenggunaList.as_view(), name='user-list'),
    path('user/<int:id_pengguna>/', views.PenggunaDetail.as_view(), name='user-detail'),
    path('pengguna/', views.PenggunaList.as_view(), name='pengguna-list'),
    path('pengguna/<int:id_pengguna>/', views.PenggunaDetail.as_view(), name='pengguna-detail'),

    # Siswa, Admin & Guru
    path('siswa/', views.SiswaList.as_view(), name='siswa-list'),
    path('siswa/<int:id_siswa>/', views.SiswaDetail.as_view(), name='siswa-detail'),
    path('admin-user/', views.AdminList.as_view(), name='admin-list'),
    path('admin-user/<int:id_admin>/', views.AdminDetail.as_view(), name='admin-detail'),
    path('guru/', views.GuruList.as_view(), name='guru-list'),
    path('guru/<int:id_guru>/', views.GuruDetail.as_view(), name='guru-detail'),

    # Materi
    path('materi/', views.MateriList.as_view(), name='materi-list'),
    path('materi/<int:id_materi>/', views.MateriDetail.as_view(), name='materi-detail'),

    # Soal & Kuis
    path('soal/', views.SoalList.as_view(), name='soal-list'),
    path('soal/<int:id_soal>/', views.SoalDetail.as_view(), name='soal-detail'),
    path('kuis/', views.KuisList.as_view(), name='kuis-list'),
    path('kuis/<int:id_kuis>/', views.KuisDetail.as_view(), name='kuis-detail'),

    # Pengumpulan (Link Bruno) & Hasil Kuis (Link Lama)
    path('pengumpulan/', views.HasilKuisList.as_view(), name='pengumpulan-list'),
    path('pengumpulan/<int:id_hasil>/', views.HasilKuisDetail.as_view(), name='pengumpulan-detail'),
    path('hasil-kuis/', views.HasilKuisList.as_view(), name='hasil-kuis-list'),
    path('hasil-kuis/<int:id_hasil>/', views.HasilKuisDetail.as_view(), name='hasil-kuis-detail'),

    # Nilai (Link Bruno) & Penilaian (Link Lama)
    path('nilai/', views.PenilaianList.as_view(), name='nilai-list'),
    path('nilai/<int:id_penilaian>/', views.PenilaianDetail.as_view(), name='nilai-detail'),
    path('penilaian/', views.PenilaianList.as_view(), name='penilaian-list'),
    path('penilaian/<int:id_penilaian>/', views.PenilaianDetail.as_view(), name='penilaian-detail'),

    # Matakuliah (Link Bruno) & Mata Kuliah (Link Lama)
    path('matakuliah/', views.MataKuliahList.as_view(), name='matakuliah-list'),
    path('matakuliah/<int:id_mata_kuliah>/', views.MataKuliahDetail.as_view(), name='matakuliah-detail'),
    path('mata-kuliah/', views.MataKuliahList.as_view(), name='mata-kuliah-list'),
    path('mata-kuliah/<int:id_mata_kuliah>/', views.MataKuliahDetail.as_view(), name='mata-kuliah-detail'),

    # Tugas
    path('tugas/', views.TugasList.as_view(), name='tugas-list'),
    path('tugas/<int:id_tugas>/', views.TugasDetail.as_view(), name='tugas-detail'),

    # Ujian
    path('ujian/', views.UjianList.as_view(), name='ujian-list'),
    path('ujian/<int:id_ujian>/', views.UjianDetail.as_view(), name='ujian-detail'),

    # Pengumuman
    path('pengumuman/', views.PengumumanList.as_view(), name='pengumuman-list'),
    path('pengumuman/<int:id_pengumuman>/', views.PengumumanDetail.as_view(), name='pengumuman-detail'),

    # Diskusi
    path('diskusi/', views.DiskusiList.as_view(), name='diskusi-list'),
    path('diskusi/<int:id_diskusi>/', views.DiskusiDetail.as_view(), name='diskusi-detail'),
]

