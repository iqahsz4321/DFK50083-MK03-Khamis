def bersihkan_data(data_mentah):
    """
    Membersihkan data mentah dan memulangkan
    senarai buku yang telah diproses.

    Parameter:
    data_mentah (str)

    Return:
    list
    """

    data_mentah = data_mentah.strip()

    senarai = data_mentah.split(",")

    data_bersih = []

    for buku in senarai:

        buku = buku.strip()
        data = buku.split(":")

        if len(data) != 4:
            continue

        try:

            id_buku = data[0].upper()

            tajuk = data[1].replace("\n", " ")
            tajuk = tajuk.title()

            harga = float(data[2].replace(" ", ""))

            stok = int(data[3])

            data_bersih.append(
                (id_buku, tajuk, harga, stok)
            )

        except ValueError:

            print("Ralat data :", buku)

    return data_bersih