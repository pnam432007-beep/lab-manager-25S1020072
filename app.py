def tim_thiet_bi(ma_tb):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            return tb
    return None


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    tb = tim_thiet_bi(ma_tb)
    if tb is None or tb["nguoi_muon"] is not None:
        return False
    tb["nguoi_muon"] = ma_sv
    tb["so_ngay"] = so_ngay
    return True