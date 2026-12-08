import json

namaFile = 'data.json'

dataDefault = {
    'totalJam' : 0.0,
    'totalDay' : 0,
    'riwayat' : []
}


def muatData():
    try:
        with open(namaFile, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def simpanData(daftar):
    with open(namaFile, 'w') as f:
        json.dump(daftar, f, indent = 4)