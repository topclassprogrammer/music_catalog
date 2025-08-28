from rest_framework import serializers

from backend.models import Artist, Album, Song


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = ["id", "name"]
        read_only_fields = ["id"]


class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Album
        fields = ["id", "artist", "year"]
        read_only_fields = ["id"]


class SongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Song
        fields = ["id", "name", "number_in_album", "album"]
        read_only_fields = ["id"]
