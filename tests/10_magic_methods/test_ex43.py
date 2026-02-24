"""Tests for Exercise 43: Container Dunder Methods"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex43_container import Playlist


class TestPlaylistContainer(unittest.TestCase):
    """Tests for the Playlist class container methods."""

    def test_init_empty_playlist(self):
        """Playlist with no songs should start empty."""
        pl = Playlist("My Mix")
        self.assertEqual(
            len(pl), 0,
            "A new Playlist with no songs should have length 0"
        )

    def test_init_with_songs(self):
        """Playlist should accept an initial list of songs."""
        pl = Playlist("Hits", ["Song A", "Song B"])
        self.assertEqual(
            len(pl), 2,
            "Playlist initialised with 2 songs should have length 2"
        )

    def test_add_song(self):
        """add() should append a song to the playlist."""
        pl = Playlist("Mix")
        pl.add("Bohemian Rhapsody")
        self.assertEqual(
            len(pl), 1,
            "After adding one song, len() should return 1"
        )

    def test_getitem(self):
        """Indexing should return the song at the given position."""
        pl = Playlist("Mix")
        pl.add("Song A")
        pl.add("Song B")
        self.assertEqual(
            pl[0], "Song A",
            "pl[0] should return the first song added"
        )
        self.assertEqual(
            pl[1], "Song B",
            "pl[1] should return the second song added"
        )

    def test_contains_true(self):
        """'in' operator should return True for songs in the playlist."""
        pl = Playlist("Mix")
        pl.add("Bohemian Rhapsody")
        self.assertTrue(
            "Bohemian Rhapsody" in pl,
            "'Bohemian Rhapsody' in pl should be True after adding it"
        )

    def test_contains_false(self):
        """'in' operator should return False for songs not in the playlist."""
        pl = Playlist("Mix")
        self.assertFalse(
            "Unknown Song" in pl,
            "'Unknown Song' in pl should be False when it was never added"
        )

    def test_mutable_default_not_shared(self):
        """Each Playlist instance should have its own songs list."""
        pl1 = Playlist("A")
        pl2 = Playlist("B")
        pl1.add("Song")
        self.assertEqual(
            len(pl2), 0,
            "Adding a song to one Playlist should not affect another — "
            "beware of mutable default arguments"
        )

    def test_name_stored(self):
        """Playlist should store the name attribute."""
        pl = Playlist("Road Trip")
        self.assertEqual(
            pl.name, "Road Trip",
            "Playlist.name should store the value passed to __init__"
        )


if __name__ == "__main__":
    unittest.main()
