
def tong_phi(ds_phi):
    if len(ds_phi) == 0:
        return 0

    return ds_phi[0] + tong_phi(ds_phi[1:])


def la_doi_xung(ma):
    if len(ma) <= 1:
        return True

    if ma[0] != ma[-1]:
        return False

    return la_doi_xung(ma[1:-1])
