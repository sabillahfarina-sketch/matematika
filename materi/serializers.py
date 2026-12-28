from rest_framework import serializers

from materi.models import (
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


class AdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Admin
        fields = "__all__"


class GuruSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guru
        fields = "__all__"


class KelasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kelas
        fields = "__all__"


class SiswaSerializer(serializers.ModelSerializer):
    nama_kelas = serializers.ReadOnlyField(source="id_kelas.nama_kelas")

    class Meta:
        model = Siswa
        fields = "__all__"


class MateriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Materi
        fields = "__all__"


class SoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Soal
        fields = "__all__"


class KuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kuis
        fields = "__all__"


class HasilKuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = HasilKuis
        fields = "__all__"


class PenggunaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengguna
        fields = "__all__"


class MataKuliahSerializer(serializers.ModelSerializer):
    class Meta:
        model = MataKuliah
        fields = "__all__"


class TugasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tugas
        fields = "__all__"


class UjianSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ujian
        fields = "__all__"


class PenilaianSerializer(serializers.ModelSerializer):
    class Meta:
        model = Penilaian
        fields = "__all__"


class PengumumanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengumuman
        fields = "__all__"


class DiskusiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diskusi
        fields = "__all__"
