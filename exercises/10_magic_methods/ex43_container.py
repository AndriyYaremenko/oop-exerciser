"""
Exercise 43: Container Dunder Methods

Making a class behave like a container means implementing __len__,
__getitem__, and __contains__.

Requirements:
    - Create a class `Playlist` with __init__(self, name, songs=None).
      If songs is None, default to an empty list.
    - add(self, song) appends a song to the internal list.
    - __len__ returns the number of songs.
    - __getitem__(self, index) returns the song at the given index.
    - __contains__(self, song) returns True if the song is in the list.

Example:
    >>> pl = Playlist("Road Trip")
    >>> pl.add("Bohemian Rhapsody")
    >>> len(pl)
    1
    >>> pl[0]
    'Bohemian Rhapsody'
    >>> "Bohemian Rhapsody" in pl
    True
"""


# TODO: Define the Playlist class
# FIXME: Implement __init__ (be careful with mutable default arguments!)
# FIXME: Implement add() to append a song
# FIXME: Implement __len__ returning the count of songs
# FIXME: Implement __getitem__ returning song by index
# FIXME: Implement __contains__ checking membership
