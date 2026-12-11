"""
URL configuration for matematika project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""



from django.contrib import admin
from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    # 1. Wajib paling atas agar tidak bentrok dengan rute lainnya
    path('admin/', admin.site.urls),

    # 2. Endpoint autentikasi token DRF
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),

    # 3. Prefix sesuai URL yang dipanggil di aplikasi Bruno (/penilaian-api/...)
    path('penilaian-api/', include('materi.urls')),

    # 4. Seluruh endpoint aplikasi materi tanpa prefix (contoh: /kelas/, /materi/)
    path('', include('materi.urls')),

    # 5. Endpoint folder materi/api/urls.py
    path('api/', include('materi.api.urls')),
]
