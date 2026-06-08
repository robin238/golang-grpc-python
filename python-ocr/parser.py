import re

def get_next_value(lines, label):
    for i, line in enumerate(lines):
        if label.lower() in line.lower():
            if i + 1 < len(lines):
                return lines[i + 1].strip()
    return ""

def parse_ktp(text):

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    result = {
        "nik": "",
        "nama": "",
        "tempat_lahir": "",
        "tanggal_lahir": "",
        "jenis_kelamin": "",
        "alamat": "",
        "agama": "",
        "pekerjaan": "",
        "kewarganegaraan": "",
    }

    # NIK
    nik = re.search(r'\d{16}', text)
    if nik:
        result["nik"] = nik.group()

    # Nama
    result["nama"] = get_next_value(lines, "Nama")

    # TTL
    ttl = get_next_value(lines, "TempatTgl Lahir")

    if ttl:
        result["tempat_lahir"] = ttl.split(",")[0].strip()

        tanggal = re.search(
            r'(\d{2}[-/]\d{2}[-/]\d{4})',
            ttl
        )

        if tanggal:
            result["tanggal_lahir"] = tanggal.group(1)

    # Jenis Kelamin
    result["jenis_kelamin"] = get_next_value(
        lines,
        "Jenis Kelamin",
    )

    # Alamat
    result["alamat"] = get_next_value(
        lines,
        "Alamat",
    )

    # Agama
    result["agama"] = get_next_value(
        lines,
        "Agama",
    )

    # Pekerjaan
    result["pekerjaan"] = get_next_value(
        lines,
        "Pekerjaan",
    )

    # Kewarganegaraan
    result["kewarganegaraan"] = get_next_value(
        lines,
        "Kewarganegaraan",
    )

    return result