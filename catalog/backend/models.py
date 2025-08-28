from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=64, unique=True, db_index=True)


class Album(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE,
                               related_name="albums")
    year = models.PositiveSmallIntegerField()


class Song(models.Model):
    name = models.CharField(max_length=64)
    number_in_album = models.PositiveSmallIntegerField()
    album = models.ForeignKey(Album, on_delete=models.CASCADE,
                              related_name="songs")
    class Meta:
        constraints = [models.UniqueConstraint(
            fields=["name", "number_in_album", "album"],
            name='unique_song_name_in_album')]
