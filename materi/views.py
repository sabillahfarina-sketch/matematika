from rest_framework import generics
from .models import (
    Admin,
    Guru,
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
from .serializers import (
    AdminSerializer,
    GuruSerializer,
    KelasSerializer,
    SiswaSerializer,
    MateriSerializer,
    SoalSerializer,
    KuisSerializer,
    HasilKuisSerializer,
    PenggunaSerializer,
    MataKuliahSerializer,
    TugasSerializer,
    UjianSerializer,
    PenilaianSerializer,
    PengumumanSerializer,
    DiskusiSerializer,
)


# Admin
class AdminList(generics.ListCreateAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer


class AdminDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer
    lookup_field = 'id_admin'


# Guru
class GuruList(generics.ListCreateAPIView):
    queryset = Guru.objects.all()
    serializer_class = GuruSerializer


class GuruDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Guru.objects.all()
    serializer_class = GuruSerializer
    lookup_field = 'id_guru'


# Kelas
class KelasList(generics.ListCreateAPIView):
    queryset = Kelas.objects.all()
    serializer_class = KelasSerializer


class KelasDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Kelas.objects.all()
    serializer_class = KelasSerializer
    lookup_field = 'id_kelas'


# Siswa
class SiswaList(generics.ListCreateAPIView):
    queryset = Siswa.objects.all()
    serializer_class = SiswaSerializer


class SiswaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Siswa.objects.all()
    serializer_class = SiswaSerializer
    lookup_field = 'id_siswa'


# Materi
class MateriList(generics.ListCreateAPIView):
    queryset = Materi.objects.all()
    serializer_class = MateriSerializer


class MateriDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Materi.objects.all()
    serializer_class = MateriSerializer
    lookup_field = 'id_materi'


# Soal
class SoalList(generics.ListCreateAPIView):
    queryset = Soal.objects.all()
    serializer_class = SoalSerializer


class SoalDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Soal.objects.all()
    serializer_class = SoalSerializer
    lookup_field = 'id_soal'


# Kuis
class KuisList(generics.ListCreateAPIView):
    queryset = Kuis.objects.all()
    serializer_class = KuisSerializer


class KuisDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Kuis.objects.all()
    serializer_class = KuisSerializer
    lookup_field = 'id_kuis'


# Hasil Kuis
class HasilKuisList(generics.ListCreateAPIView):
    queryset = HasilKuis.objects.all()
    serializer_class = HasilKuisSerializer


class HasilKuisDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = HasilKuis.objects.all()
    serializer_class = HasilKuisSerializer
    lookup_field = 'id_hasil'


# Pengguna
class PenggunaList(generics.ListCreateAPIView):
    queryset = Pengguna.objects.all()
    serializer_class = PenggunaSerializer


class PenggunaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Pengguna.objects.all()
    serializer_class = PenggunaSerializer
    lookup_field = 'id_pengguna'


# Mata Kuliah
class MataKuliahList(generics.ListCreateAPIView):
    queryset = MataKuliah.objects.all()
    serializer_class = MataKuliahSerializer


class MataKuliahDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = MataKuliah.objects.all()
    serializer_class = MataKuliahSerializer
    lookup_field = 'id_mata_kuliah'


# Tugas
class TugasList(generics.ListCreateAPIView):
    queryset = Tugas.objects.all()
    serializer_class = TugasSerializer


class TugasDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tugas.objects.all()
    serializer_class = TugasSerializer
    lookup_field = 'id_tugas'


# Ujian
class UjianList(generics.ListCreateAPIView):
    queryset = Ujian.objects.all()
    serializer_class = UjianSerializer


class UjianDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ujian.objects.all()
    serializer_class = UjianSerializer
    lookup_field = 'id_ujian'


# Penilaian
class PenilaianList(generics.ListCreateAPIView):
    queryset = Penilaian.objects.all()
    serializer_class = PenilaianSerializer


class PenilaianDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Penilaian.objects.all()
    serializer_class = PenilaianSerializer
    lookup_field = 'id_penilaian'


# Pengumuman
class PengumumanList(generics.ListCreateAPIView):
    queryset = Pengumuman.objects.all()
    serializer_class = PengumumanSerializer


class PengumumanDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Pengumuman.objects.all()
    serializer_class = PengumumanSerializer
    lookup_field = 'id_pengumuman'


# Diskusi
class DiskusiList(generics.ListCreateAPIView):
    queryset = Diskusi.objects.all()
    serializer_class = DiskusiSerializer


class DiskusiDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Diskusi.objects.all()
    serializer_class = DiskusiSerializer
    lookup_field = 'id_diskusi'
