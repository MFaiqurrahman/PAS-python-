def cek(daftar):
    if not daftar:
        return "BELUM ADA DATA", 0.0, 0, 0.0, "Silahkan masukan riwayat screen time pertama!"

    totalJam = sum(item['jam'] for item in daftar)
    totalDay = len(daftar)
    rata2 = totalJam / totalDay

    if rata2 <= 5.0:
        tingkat = "Sehat & Aman"
        saran = "Tetap pertahankan! Tetap jaga kesehatan mata dan tubuh dengan istirahat yang cukup."
    
    elif rata2 <= 8.0:
        tingkat = "Waspada & Perlu Diperhatikan"
        saran = "Perhatikan kesehatan mata dan tubuh. seimbangkan dengan istirahat yang cukup dan aktivitas fisik."

    else:
        tingkat = "Berbahaya & Perlu Dihentikan"
        saran = "Segera hentikan kebiasaan screen time yang berlebihan. Agar kesehatan mata dan tubuh tetap terjaga."

    return tingkat, totalJam, totalDay, rata2, saran

# CREATE 
def Iharian(daftar, tanggal, jam):
    daftar.append({
        'tanggal' : tanggal,
        'jam' : round(jam, 1)
    })

# UPDATE
def Uharian(daftar, nomor, jamNEW):
    if 1 <= nomor <= len(daftar):
        daftar[nomor - 1]['jam'] = round(jamNEW, 1)
        return True
    return False

# DELETE
def hapus(daftar, nomor):
    if 1 <= nomor <= len(daftar):
        daftar.pop(nomor - 1)
        return True
    return False
