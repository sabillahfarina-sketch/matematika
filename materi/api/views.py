

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from materi.serializers import SiswaSerializer, MateriSerializer
from materi.models import Siswa, Materi


# GET DAN POST: Data siswa
class SiswaList(APIView):

    # GET: Menampilkan semua siswa
    def get(self, request):
        siswa = Siswa.objects.all()
        serializer = SiswaSerializer(siswa, many=True)
        return Response(serializer.data)

    # POST: Menambahkan siswa
    def post(self, request):
        serializer = SiswaSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )  

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# GET, PUT, DELETE: Data siswa berdasarkan ID
class SiswaDetail(APIView):

    # GET: Menampilkan satu siswa
    def get(self, request, id, format=None):
        siswa = Siswa.objects.get(id_siswa=id)
        serializer = SiswaSerializer(siswa)
        return Response(serializer.data)

    # PUT: Mengubah data siswa
    def put(self, request, id, format=None):
        siswa = Siswa.objects.get(id_siswa=id)
        serializer = SiswaSerializer(
            siswa,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: Menghapus siswa
    def delete(self, request, id, format=None):
        siswa = Siswa.objects.get(id_siswa=id)
        siswa.delete()

        return Response(
            {"pesan": "Data siswa berhasil dihapus"},
            status=status.HTTP_200_OK
        )


# GET MATERI: Menampilkan materi berdasarkan ID
class MateriDetail(APIView):

    def get(self, request, id, format=None):
        materi = Materi.objects.get(id_materi=id)
        serializer = MateriSerializer(materi)
        return Response(serializer.data)
