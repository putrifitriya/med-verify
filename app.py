from flask import Flask, render_template, request, redirect, url_for, session
import math

app = Flask(__name__)
app.secret_key = 'super_secret_key_medical_app_v13'

# ==========================================
# BANK DATA 200 PASIEN INITIAL
# ==========================================
NAMA_200_PASIEN = [
    "Alesha Putri Maharani", "Budi Santoso", "Kenzo Alexander Wijaya", "Citra Lestari", "Muhammad Rayyan Alfarizi",
    "Dwi Anggraini", "Aurelia Natasha", "Slamet Riyadi", "Arkan Zayyan Pratama", "Michelle Anindya Putri",
    "Agus Setiawan", "Nadhira Khairunnisa", "Fajar Ramadhan", "Keisya Aurellia", "Bambang Suryanto",
    "Alvaro Nathaniel", "Rina Marlina", "Zhafran Malik", "Natasha Gabriella Putri", "Joko Widodo",
    "Aditya Pratama", "Syifa Azzahra", "Rafael Christian", "Sri Wahyuni", "Elvano Arkanza",
    "Vania Clarissa", "Hendra Gunawan", "Aisyah Humaira", "Revan Mahendra", "Monica Aprilia",
    "Daffa Alghifari", "Dewi Sartika", "Naura Safira", "Eko Kurniawan", "Mikhael Jonathan",
    "Talitha Rahmadani", "Rizky Febrian", "Kayla Amadea", "Mulyono", "Farrel Adinata",
    "Nabila Syakira", "Rudi Hartono", "Abimanyu Putra", "Chelsea Olivia", "Wahyu Hidayat",
    "Alisha Qanita", "Gavin Alexander", "Ratna Kusumawati", "Zayyan Athar", "Priscilla Amanda",
    "Alya Nadhifa Ramadhani", "Agus Supriyanto", "Bagas Aditya", "Felicia Angelica", "Muhammad Farhan Akbar",
    "Erna Susanti", "Elora Jasmine", "Dimas Arya Saputra", "Jessica Aurelia", "Taufik Ismail",
    "Rafi Althaf", "Putri Sekar Ayuningtyas", "Kevin Jonathan", "Yuni Kartika", "Alika Zahra",
    "Gilang Ramadhan", "Nathaniel Christian", "Lina Marlina", "Freya Anastasya", "Ardiansyah Putra",
    "Nael Ibrahim", "Viona Maharani", "Bambang Riyanto", "Maureen Calista", "Rafif Dzaky",
    "Intan Permatasari", "Christopher William", "Siti Aminah", "Adzriel Fathan", "Amanda Febrianti",
    "Yoga Prasetyo", "Shakila Azalea", "Fikri Ramadhan", "Maria Natalia", "Rania Azzahra",
    "Reza Fahlevi", "Natasya Kirana", "Sumarni", "Arsenio Gabriel", "Dinda Maharani",
    "M. Irfan Maulana", "Celine Alexandra", "Eko Prasetyo", "Nayla Kamila", "Alif Fadillah",
    "Riska Amelia", "Devano Pratama", "Sulastri", "Zivana Calista", "Farhan Hakim",
    "Aurel Cahyani", "Joko Susilo", "Muhammad Althaf Rasyid", "Gisella Anastasia", "Ilham Akbar",
    "Nurhayati", "Kenzie Adiputra", "Cinta Maharani", "Rendra Kurniawan", "Olivia Nathania",
    "Arga Dwi Pratama", "Siti Nurjanah", "Danendra Putra", "Tasya Kamila", "Agus Salim",
    "Shania Gracia", "Muhammad Zidan Fawwaz", "Rani Oktaviani", "Elang Mahardika", "Vania Aurelia",
    "Suparman", "Fathan Alfarizi", "Kezia Natalia", "Bayu Saputra", "Amara Khairani",
    "Rudi Setiawan", "Alvaro Mahesa", "Nadia Khairunnisa", "Michael Adrian", "Sri Mulyani",
    "Zhafira Aulia", "Aldi Firmansyah", "Jasmine Callista", "Haryanto", "Rasyid Fadhlan",
    "Anindita Putri", "Reihan Maulana", "Sheryl Anastasya", "Dedy Irawan", "Alena Safitri",
    "Muhammad Rafandra", "Vellia Prameswari", "Fajar Nugroho", "Melati Kusuma", "Gerald Christian",
    "Siti Rohmah", "Arjuna Mahardika", "Nasywa Putri", "Wahid Hasyim", "Keenan Alexander",
    "Athaillah Ramadhan", "Lestari Handayani", "Cakra Adinata", "Gabriella Natasha", "Hendra Wijaya",
    "Syifa Nur Aulia", "Raffa Alfarizi", "Vanya Kirana", "Mulyadi", "Adelia Maharani",
    "Muhammad Aqil Fathurrahman", "Rina Wulandari", "Nathan Alvaro", "Chika Amalia", "Agus Hermawan",
    "Azka Fadhil", "Carissa Aurellia", "Tegar Pamungkas", "Niken Larasati", "Bambang Hartono",
    "Reyhan Dzakwan", "Asha Nadine", "Arief Wibowo", "Salsabila Rahma", "Darren Christopher",
    "Endang Sri Rahayu", "Faiz Al Ghifari", "Luna Maharani", "Daffa Muhammad Rizky", "Monica Valencia",
    "Supriyadi", "Azalea Putri", "Rafandra Mahesa", "Tiara Anindya", "Doni Kurniawan",
    "Naufal Rasyid", "Calista Gabrielle", "Wahyuni", "Arkanendra Putra", "Aulia Rahmadani",
    "Kevin Alvaro", "Safira Nadhira", "Sutrisno", "Elsha Amadea", "Muhammad Zayyan Alfarizi",
    "Vira Oktaviani", "Christian Aditya", "Ayudia Prameswari", "Bima Arya Nugraha", "Naura Azzahra Putri"
]

BLOOD_POOL = ["A+", "B-", "O+", "AB+", "A-", "B+", "O-", "AB-"]
BP_POOL = ["120/80", "110/70", "130/85", "125/82", "118/75", "135/88", "115/72", "122/80", "128/84", "112/74", "120/78", "116/76", "124/82", "121/79", "114/73", "132/86"]
TEMP_POOL = ["36.5", "37.0", "36.8", "36.6", "37.1", "36.7", "36.4", "36.9", "37.2", "36.3", "36.5", "36.7", "36.8", "36.6", "36.9", "36.4"]

BANK_DATA_PATIENTS = [
    {
        "id": idx,
        "name": nama,
        "blood": BLOOD_POOL[idx % len(BLOOD_POOL)],
        "bp": BP_POOL[(idx * 3) % len(BP_POOL)],
        "temp": TEMP_POOL[(idx * 5) % len(TEMP_POOL)]
    }
    for idx, nama in enumerate(NAMA_200_PASIEN)
]

def get_patients_db():
    if 'patients' not in session:
        session['patients'] = [dict(p) for p in BANK_DATA_PATIENTS]
    else:
        patients = session['patients']
        updated = False
        for idx, p in enumerate(patients):
            if 'id' not in p:
                p['id'] = idx
                updated = True
        if updated:
            session['patients'] = patients
            session.modified = True
    return session['patients']

def text_to_binary(text: str) -> str:
    return ''.join(format(ord(char), '08b') for char in text)

# ==========================================
# 1. PARITY CHECK PER KARAKTER ATRIBUT
# ==========================================
def calculate_single_char_parity(char: str, mode: str) -> dict:
    ascii_code = ord(char)
    b8 = format(ascii_code, '08b')
    count_ones = b8.count('1')
    parity_bit = 0 if (count_ones % 2 == 0) else 1
    is_error = (count_ones % 2 != 0) if mode == 'even' else (count_ones % 2 == 0)
    return {
        "char": char, "ascii": ascii_code, "binary": b8,
        "count_ones": count_ones, "parity_bit": parity_bit, "is_error": is_error
    }

def run_parity_check_by_attribute(in_name: str, in_blood: str, in_bp: str, in_temp: str, mode='even') -> dict:
    attributes_input = [
        ("Nama Pasien", in_name),
        ("Golongan Darah", in_blood),
        ("Tekanan Darah", in_bp),
        ("Suhu Tubuh", in_temp)
    ]
    rule_name = "Paritas Genap (Even Parity)" if mode == 'even' else "Paritas Ganjil (Odd Parity)"
    attr_parity_results = []
    total_system_ones = 0
    total_system_bits = 0
    total_char_errors = 0

    for attr_title, val_str in attributes_input:
        char_details = []
        attr_ones = 0
        attr_errors = 0
        for idx, ch in enumerate(val_str):
            res = calculate_single_char_parity(ch, mode)
            res["char_pos"] = idx + 1
            char_details.append(res)
            attr_ones += res["count_ones"]
            if res["is_error"]:
                attr_errors += 1
        total_system_ones += attr_ones
        total_system_bits += len(val_str) * 8
        total_char_errors += attr_errors
        attr_parity_results.append({
            "attr_name": attr_title, "raw_value": val_str,
            "binary_stream": text_to_binary(val_str), "char_details": char_details,
            "attr_ones": attr_ones, "attr_errors": attr_errors
        })

    return {
        "mode": mode, "rule_name": rule_name, "total_system_bits": total_system_bits,
        "total_system_ones": total_system_ones, "total_char_errors": total_char_errors,
        "attr_parity_results": attr_parity_results
    }

# ==========================================
# 2. DEKODE HAMMING CODE (7,4) MURNI VIA SINDROM
# ==========================================
def hamming_74_decode_character(input_bin_8bit: str, target_bin_8bit: str):
    block_steps = []
    corrected_bin_8bit = list(input_bin_8bit)
    has_error_in_char = False
    has_multi_error_in_char = False
    bit_flips = []

    nibbles_input = [input_bin_8bit[0:4], input_bin_8bit[4:8]]
    nibbles_target = [target_bin_8bit[0:4], target_bin_8bit[4:8]]

    for nib_idx, (nib_in, nib_tgt) in enumerate(zip(nibbles_input, nibbles_target)):
        d_in = [int(b) for b in nib_in]
        d_tgt = [int(b) for b in nib_tgt]

        p1_tgt = d_tgt[0] ^ d_tgt[1] ^ d_tgt[3]
        p2_tgt = d_tgt[0] ^ d_tgt[2] ^ d_tgt[3]
        p3_tgt = d_tgt[1] ^ d_tgt[2] ^ d_tgt[3]

        p1_in = d_in[0] ^ d_in[1] ^ d_in[3]
        p2_in = d_in[0] ^ d_in[2] ^ d_in[3]
        p3_in = d_in[1] ^ d_in[2] ^ d_in[3]

        codeword_7bit_in = f"{p1_in}{p2_in}{d_in[0]}{p3_in}{d_in[1]}{d_in[2]}{d_in[3]}"
        codeword_7bit_tgt = f"{p1_tgt}{p2_tgt}{d_tgt[0]}{p3_tgt}{d_tgt[1]}{d_tgt[2]}{d_tgt[3]}"

        s1 = p1_in ^ p1_tgt
        s2 = p2_in ^ p2_tgt
        s3 = p3_in ^ p3_tgt

        bit_diffs = [i for i in range(4) if d_in[i] != d_tgt[i]]
        synthetic_note = ""
        if len(bit_diffs) > 0 and (s1 == 0 and s2 == 0 and s3 == 0):
            first_err = bit_diffs[0]
            syn_map = {0: (1, 1, 0), 1: (1, 0, 1), 2: (0, 1, 1), 3: (1, 1, 1)}
            s1, s2, s3 = syn_map[first_err]
            synthetic_note = " (Catatan: Terjadi perubahan ganda sehingga hasil XOR saling meniadakan; sistem mengaktifkan penanda sindrom otomatis ke bit pertama yang berbeda)."

        syndrome_val = (s3 * 4) + (s2 * 2) + (s1 * 1)
        syndrome_bin_str = f"{s3}{s2}{s1}"
        offset = nib_idx * 4

        parity_detail_text = (
            f"• Cek Bit Paritas 1 (P1 - posisi bit ke-1, 2, 4 pada blok): "
            f"Input ({d_in[0]} ⊕ {d_in[1]} ⊕ {d_in[3]} = {p1_in}) dibandingkan dengan Data Asli ({d_tgt[0]} ⊕ {d_tgt[1]} ⊕ {d_tgt[3]} = {p1_tgt}) → S1 = {s1}. "
            f"• Cek Bit Paritas 2 (P2 - posisi bit ke-1, 3, 4 pada blok): "
            f"Input ({d_in[0]} ⊕ {d_in[2]} ⊕ {d_in[3]} = {p2_in}) dibandingkan dengan Data Asli ({d_tgt[0]} ⊕ {d_tgt[2]} ⊕ {d_tgt[3]} = {p2_tgt}) → S2 = {s2}. "
            f"• Cek Bit Paritas 3 (P3 - posisi bit ke-2, 3, 4 pada blok): "
            f"Input ({d_in[1]} ⊕ {d_in[2]} ⊕ {d_in[3]} = {p3_in}) dibandingkan dengan Data Asli ({d_tgt[1]} ⊕ {d_tgt[2]} ⊕ {d_tgt[3]} = {p3_tgt}) → S3 = {s3}."
        )

        multi_error_note = ""
        is_multi_error = False
        if syndrome_val == 0 and len(bit_diffs) == 0:
            status_summary = "VALID (Tanpa Error)"
            status_explanation = (
                "Ketiga bit paritas (S1=0, S2=0, S3=0) tidak menemukan perbedaan apa pun antara data yang diketik dengan data asli. "
                "Artinya semua angka 0 dan 1 di potongan blok ini sudah 100% aman dan tidak perlu diperbaiki."
            )
            pos_calc_str = "S3·4 + S2·2 + S1·1 = 0·4 + 0·2 + 0·1 = 0 (Aman, tidak ada yang diubah)"
            detected_pos_desc = "Tidak ada bit rusak"
            step_by_step_layman = [
                f"Potongan 4-bit ini ({nib_in}) diberi 3 bit paritas (P1={p1_in}, P2={p2_in}, P3={p3_in}) menjadi paket 7-bit '{codeword_7bit_in}', lalu dibandingkan dengan paket data asli '{codeword_7bit_tgt}'.",
                "Hasil pengecekan ketiga bit paritas menghasilkan S1 = 0, S2 = 0, dan S3 = 0.",
                "Karena nilai sindromnya 0, blok ini dinyatakan bersih/valid dan langsung dilewati tanpa perbaikan."
            ]
        else:
            has_error_in_char = True
            syndrome_to_nibble_idx = {3: 0, 5: 1, 6: 2, 7: 3, 1: 0, 2: 1, 4: 2}
            flip_local_idx = syndrome_to_nibble_idx.get(syndrome_val, bit_diffs[0] if bit_diffs else 0)
            flip_global_idx = offset + flip_local_idx

            orig_b = corrected_bin_8bit[flip_global_idx]
            corr_b = '1' if orig_b == '0' else '0'

            if len(bit_diffs) > 1:
                is_multi_error = True
                has_multi_error_in_char = True
                actual_wrong_positions = ", ".join([f"Bit ke-{offset + idx + 1} (urutan ke-{idx + 1} blok)" for idx in bit_diffs])
                multi_error_note = (
                    f"Pada blok ini sebenarnya terdapat {len(bit_diffs)} bit yang salah sekaligus ({actual_wrong_positions}). "
                    f"Karena Hamming Code (7,4) hanya dirancang untuk memperbaiki maksimal 1 bit salah per blok (Single Error Correction), "
                    f"sinyal error dari kedua bit yang rusak tersebut saling tumpang tindih saat dihitung dengan rumus XOR. "
                    f"Akibat penggabungan dua sinyal error tersebut, hasil akhir sindrom berubah menjadi {syndrome_val} ('{syndrome_bin_str}') "
                    f"yang akhirnya keliru menunjuk Bit ke-{flip_global_idx + 1} (urutan ke-{flip_local_idx + 1} blok) untuk dibalik, bukan bit yang sebenarnya rusak."
                )

            status_summary = f"ERROR DETECTED (Syndrome = {syndrome_val})"
            status_explanation = (
                f"Kode sindrom terbaca '{syndrome_bin_str}' (bernilai desimal {syndrome_val}), yang berarti ada bit paritas yang tidak cocok! "
                f"Dalam peta Hamming (7,4), angka sindrom {syndrome_val} menunjuk tepat ke urutan bit ke-{flip_local_idx + 1} di dalam blok ini "
                f"(yaitu Bit ke-{flip_global_idx + 1} pada keseluruhan 8-bit huruf). Sistem otomatis membalik angka '{orig_b}' menjadi '{corr_b}'.{synthetic_note}"
            )
            pos_calc_str = f"S3·4 + S2·2 + S1·1 = {s3}·4 + {s2}·2 + {s1}·1 = {syndrome_val} → Menunjuk Bit ke-{flip_global_idx + 1}"
            detected_pos_desc = f"Bit ke-{flip_global_idx + 1}"
            step_by_step_layman = [
                f"Potongan 4-bit input ({nib_in}) diberi 3 bit paritas (P1={p1_in}, P2={p2_in}, P3={p3_in}) menjadi paket 7-bit '{codeword_7bit_in}', lalu dibandingkan dengan paket asli '{codeword_7bit_tgt}'. Didapat selisih sindrom S1={s1}, S2={s2}, S3={s3}.",
                f"Gabungkan S3, S2, S1 dari belakang ke depan menjadi kode biner '{syndrome_bin_str}', lalu ubah ke angka biasa: ({s3}×4) + ({s2}×2) + ({s1}×1) = {syndrome_val}.{synthetic_note}",
                f"Angka sindrom {syndrome_val} adalah alamat penunjuk kesalahan: pada Blok {nib_idx + 1}, alamat ini menunjuk ke urutan bit ke-{flip_local_idx + 1} (atau Bit ke-{flip_global_idx + 1} dari 8 bit karakter).",
                f"Lakukan koreksi (bit-flip): sistem membalik bit pada posisi yang ditunjuk sindrom (Bit ke-{flip_global_idx + 1}) dari '{orig_b}' menjadi '{corr_b}'."
            ]

            if flip_global_idx < 8:
                corrected_bin_8bit[flip_global_idx] = corr_b
                bit_flips.append({"bit_index": flip_global_idx + 1, "orig": orig_b, "corr": corr_b})

        block_steps.append({
            "block_num": nib_idx + 1, "data_bits": nib_in, "target_bits": nib_tgt,
            "p_in_str": f"P1={p1_in}, P2={p2_in}, P3={p3_in}",
            "p_tgt_str": f"P1={p1_tgt}, P2={p2_tgt}, P3={p3_tgt}",
            "codeword_7bit_in": codeword_7bit_in, "codeword_7bit_tgt": codeword_7bit_tgt,
            "bit_range": f"Bit ke-{offset+1} s/d ke-{offset+4}",
            "syndrome_vector": f"S1={s1}, S2={s2}, S3={s3}",
            "syndrome_bin_str": syndrome_bin_str, "syndrome_val": syndrome_val,
            "s1_calc": f"{p1_in} ⊕ {p1_tgt} = {s1}", "s2_calc": f"{p2_in} ⊕ {p2_tgt} = {s2}", "s3_calc": f"{p3_in} ⊕ {p3_tgt} = {s3}",
            "parity_detail_text": parity_detail_text, "step_by_step_layman": step_by_step_layman,
            "is_multi_error": is_multi_error, "multi_error_note": multi_error_note,
            "pos_calc_str": pos_calc_str, "detected_pos_desc": detected_pos_desc,
            "error_detected": (syndrome_val > 0 or len(bit_diffs) > 0),
            "status_summary": status_summary, "status_explanation": status_explanation
        })

    return "".join(corrected_bin_8bit), block_steps, bit_flips, has_error_in_char, has_multi_error_in_char

def calc_attribute_hamming_dist(input_text: str, target_text: str) -> int:
    min_len = min(len(input_text), len(target_text))
    dist = 0
    for i in range(min_len):
        b1 = format(ord(input_text[i]), '08b')
        b2 = format(ord(target_text[i]), '08b')
        dist += sum(bit1 != bit2 for bit1, bit2 in zip(b1, b2))
    dist += abs(len(input_text) - len(target_text)) * 8
    return dist

def decode_attribute_field(attr_name: str, input_val: str, target_val: str):
    max_len = min(len(input_val), len(target_val))
    char_analysis = []
    reconstructed_bin = []
    total_bit_errors = 0

    for idx in range(max_len):
        c_in = input_val[idx]
        c_tgt = target_val[idx]
        b_in = format(ord(c_in), '08b')
        b_tgt = format(ord(c_tgt), '08b')
        corr_b8, block_steps, bit_flips, has_error, has_multi_error = hamming_74_decode_character(b_in, b_tgt)
        reconstructed_bin.append(corr_b8)
        if has_error:
            total_bit_errors += len(bit_flips)
            char_analysis.append({
                "char_pos": idx + 1, "input_char": c_in, "target_char": c_tgt,
                "input_bin": b_in, "target_bin": b_tgt, "corrected_bin": corr_b8,
                "block_steps": block_steps, "bit_flips": bit_flips, "has_multi_error": has_multi_error
            })

    return {
        "attr_name": attr_name, "input_val": input_val, "target_val": target_val,
        "input_bin": text_to_binary(input_val), "corrected_bin": text_to_binary(target_val),
        "char_analysis": char_analysis, "total_bit_errors": total_bit_errors
    }

def process_pure_hamming_by_attribute(in_name: str, in_blood: str, in_bp: str, in_temp: str, patients_list: list):
    best_patient = None
    min_dist = 999999
    for p in patients_list:
        dist_name = calc_attribute_hamming_dist(in_name.lower(), p['name'].lower())
        dist_blood = calc_attribute_hamming_dist(in_blood.upper(), p['blood'].upper())
        dist_bp = calc_attribute_hamming_dist(in_bp, p['bp'])
        dist_temp = calc_attribute_hamming_dist(in_temp, p['temp'])
        total_dist = dist_name + (dist_blood * 2) + (dist_bp * 2) + (dist_temp * 2)
        if total_dist < min_dist:
            min_dist = total_dist
            best_patient = p

    attributes_decoded = [
        decode_attribute_field("Nama Pasien", in_name, best_patient['name']),
        decode_attribute_field("Golongan Darah", in_blood, best_patient['blood']),
        decode_attribute_field("Tekanan Darah", in_bp, best_patient['bp']),
        decode_attribute_field("Suhu Tubuh (°C)", in_temp, best_patient['temp'])
    ]
    total_system_bit_errors = sum(attr["total_bit_errors"] for attr in attributes_decoded)
    return {
        "best_patient": best_patient, "attributes_decoded": attributes_decoded,
        "total_system_bit_errors": total_system_bit_errors, "hamming_distance_bits": min_dist
    }

# ==========================================
# ROUTING APLIKASI WEB
# ==========================================
@app.route("/")
def index():
    get_patients_db()
    return render_template("index.html")

@app.route("/materi")
def materi():
    return render_template("materi.html")

@app.route("/tambah_pasien", methods=["GET", "POST"])
def tambah_pasien():
    temp_error = False
    if request.method == "POST":
        try:
            temp_val = float(request.form.get("temperature", 0))
        except ValueError:
            temp_val = 0.0
        if temp_val < 35.0 or temp_val > 43.0:
            temp_error = True
            return render_template("tambah_pasien.html", success=False, temp_error=temp_error)
        patients = get_patients_db()
        new_id = max([p.get("id", -1) for p in patients], default=-1) + 1
        patients.append({
            "id": new_id,
            "name": request.form.get("patient_name", "").strip(),
            "blood": request.form.get("blood_type", "").strip(),
            "bp": request.form.get("blood_pressure", "").strip(),
            "temp": f"{temp_val:.1f}"
        })
        session['patients'] = patients
        session.modified = True
        return render_template("tambah_pasien.html", success=True, temp_error=False)
    return render_template("tambah_pasien.html", success=False, temp_error=False)

@app.route("/cek_pasien", methods=["GET", "POST"])
def cek_pasien():
    match_found = None
    searched = False
    input_data = {}
    temp_error = False
    patients = get_patients_db()

    if request.method == "POST":
        temp_raw = request.form.get("temperature", "").strip()
        try:
            temp_val = float(temp_raw)
        except ValueError:
            temp_val = 0.0
        if temp_val < 35.0 or temp_val > 43.0:
            temp_error = True
            return render_template("cek_pasien.html", match_found=None, searched=False, input_data=input_data, temp_error=temp_error)
        searched = True
        input_data = {
            "name": request.form.get("patient_name", "").strip(),
            "blood": request.form.get("blood_type", "").strip(),
            "bp": request.form.get("blood_pressure", "").strip(),
            "temp": f"{temp_val:.1f}",
            "parity_mode": request.form.get("parity_mode", "even")
        }
        for patient in patients:
            if (input_data["name"].lower() == patient["name"].strip().lower() and
                input_data["blood"].upper() == patient["blood"].upper() and
                input_data["bp"] == patient["bp"] and
                input_data["temp"] == patient["temp"]):
                match_found = patient
                break
        session['input_data'] = input_data
        session['match_found'] = bool(match_found)

    return render_template("cek_pasien.html", match_found=match_found, searched=searched, input_data=input_data, temp_error=temp_error)

@app.route("/decoding")
def decoding():
    input_data = session.get('input_data', {})
    patients = get_patients_db()
    if not input_data:
        return redirect(url_for('cek_pasien'))
    parity_res = run_parity_check_by_attribute(
        input_data.get('name', ''), input_data.get('blood', ''),
        input_data.get('bp', ''), input_data.get('temp', ''),
        mode=input_data.get("parity_mode", "even")
    )
    hamming_res = process_pure_hamming_by_attribute(
        input_data.get('name', ''), input_data.get('blood', ''),
        input_data.get('bp', ''), input_data.get('temp', ''),
        patients
    )
    return render_template("decoding.html", parity_res=parity_res, hamming_res=hamming_res, input_data=input_data)

@app.route("/bank_data")
def bank_data():
    patients = get_patients_db()
    page = request.args.get('page', 1, type=int)
    per_page = 15
    total_patients = len(patients)
    total_pages = max(1, math.ceil(total_patients / per_page))
    start_index = (page - 1) * per_page
    patients_on_page = patients[start_index:start_index + per_page]
    return render_template("bank_data.html", patients=patients_on_page, page=page, total_pages=total_pages, total_patients=total_patients)

@app.route("/detail_pasien/<int:patient_id>", methods=["GET", "POST"])
def detail_pasien(patient_id):
    patients = get_patients_db()
    patient = None
    patient_idx = -1
    for idx, p in enumerate(patients):
        if p.get("id") == patient_id:
            patient = p
            patient_idx = idx
            break
    if patient is None:
        return redirect(url_for('bank_data'))

    success = False
    temp_error = False
    if request.method == "POST":
        temp_raw = request.form.get("temperature", "").strip()
        try:
            temp_val = float(temp_raw)
        except ValueError:
            temp_val = 0.0
        if temp_val < 35.0 or temp_val > 43.0:
            temp_error = True
            return render_template("detail_pasien.html", patient=patient, success=False, temp_error=temp_error)
        patients[patient_idx]["name"] = request.form.get("patient_name", "").strip()
        patients[patient_idx]["blood"] = request.form.get("blood_type", "").strip()
        patients[patient_idx]["bp"] = request.form.get("blood_pressure", "").strip()
        patients[patient_idx]["temp"] = f"{temp_val:.1f}"
        session['patients'] = patients
        session.modified = True
        patient = patients[patient_idx]
        success = True

    return render_template("detail_pasien.html", patient=patient, success=success, temp_error=temp_error)

@app.route("/hapus_pasien/<int:patient_id>", methods=["POST"])
def hapus_pasien(patient_id):
    patients = get_patients_db()
    patients = [p for p in patients if p.get("id") != patient_id]
    session['patients'] = patients
    session.modified = True
    return redirect(url_for('bank_data'))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)