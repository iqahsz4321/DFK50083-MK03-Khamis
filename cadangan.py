def analisis_genre(genre_haziq, genre_siti):
    """
    Analisis genre menggunakan Set.

    Parameter:
    set
    set

    Return:
    tuple
    """

    genre_sama = genre_haziq.intersection(genre_siti)

    genre_haziq_sahaja = genre_haziq.difference(genre_siti)

    semua_genre = genre_haziq.union(genre_siti)

    return (
        genre_sama,
        genre_haziq_sahaja,
        semua_genre
    )