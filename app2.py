print(muon_thiet_bi("TB01", "25S1020015", 3))  # True
print(muon_thiet_bi("TB01", "25S1020016", 2))  # False (đang được mượn)
print(muon_thiet_bi("TB99", "25S1020015", 2))  # False (không tồn tại)