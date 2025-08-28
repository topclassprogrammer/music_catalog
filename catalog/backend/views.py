from rest_framework.viewsets import ModelViewSet

from backend.models import Artist, Album, Song
from backend.serializers import (ArtistSerializer, AlbumSerializer,
                                 SongSerializer)


class ArtistViewSet(ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer


class AlbumViewSet(ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer


class SongViewSet(ModelViewSet):
    queryset = Song.objects.all()
    serializer_class = SongSerializer

