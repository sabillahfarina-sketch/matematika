from django.urls import path

from . import views

urlpatterns = [
    path("materi/<int:id>/", views.MateriDetail.as_view(), name="materi_detail"),
    path("siswa/<int:id>/", views.SiswaDetail.as_view(), name="siswa_detail"),
    path("siswa/", views.SiswaList.as_view(), name="siswa_list"),
]