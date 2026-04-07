import streamlit as st

# Data penyakit
DISEASES = {
    "JP01": "Kwashiorkor",
    "JP02": "Marasmus",
    "JP03": "Skorbut",
    "JP04": "Anemia",
}

# Data gejala
SYMPTOMS = {
    "GP01": "Kelelahan",
    "GP02": "Kulit kering dan bersisik",
    "GP03": "Rambut kering atau kusam",
    "GP04": "Perut buncit",
    "GP05": "Hilangnya massa otot",
    "GP06": "Pembengkakan di bawah kulit (edema)",
    "GP07": "Perubahan mood",
    "GP08": "Berat dan tinggi badan susah bertambah",
    "GP09": "Tubuh kurus kering",
    "GP10": "Tulang yang menonjol (tulang iga dan bahu)",
    "GP11": "Kulit lengan, paha, dan bokong tampak kendur",
    "GP12": "Wajah sayu",
    "GP13": "Nyeri otot dan sendi",
    "GP14": "Muncul titik-titik merah di kulit",
    "GP15": "Pendarahan dan pembengkakan pada gusi",
    "GP16": "Hilangnya nafsu makan",
    "GP17": "Berat badan turun",
    "GP18": "Diare",
    "GP19": "Mual",
    "GP20": "Demam",
    "GP21": "Kuku rapuh",
    "GP22": "Kesemutan di kaki",
    "GP23": "Detak jantung cepat",
    "GP24": "Nyeri dan radang lidah",
    "GP25": "Sesak napas",
}

# Rule sesuai laporan
RULES = {
    "R1": {"disease": "JP01", "symptoms": ["GP01", "GP02", "GP03", "GP04", "GP05", "GP06", "GP07", "GP08"]},
    "R2": {"disease": "JP02", "symptoms": ["GP09", "GP10", "GP11", "GP12"]},
    "R3": {"disease": "JP03", "symptoms": ["GP01", "GP13", "GP14", "GP15", "GP16"]},
    "R4": {
        "disease": "JP04",
        "symptoms": ["GP01", "GP17", "GP18", "GP19", "GP20", "GP21", "GP22", "GP23", "GP24", "GP25"],
    },
}


def rbr_inference(selected_symptoms: list[str]):
    facts = set(selected_symptoms)
    trace = [f"Fakta awal: {', '.join(sorted(facts))}"]

    disease_support = {code: 0 for code in DISEASES.keys()}
    fired_rules = []
    results = []

    # Forward chaining level-1: GPxx -> kandidat penyakit.
    changed = True
    while changed:
        changed = False
        for rule in RULES.values():
            disease_code = rule["disease"]
            for symptom_code in rule["symptoms"]:
                candidate_fact = f"CAND_{disease_code}"
                if symptom_code in facts and candidate_fact not in facts:
                    facts.add(candidate_fact)
                    trace.append(
                        f"Inferensi: {symptom_code} memicu fakta {candidate_fact}"
                    )
                    changed = True

    for rule_code, rule in RULES.items():
        disease_code = rule["disease"]
        rule_set = set(rule["symptoms"])
        overlap = len(rule_set.intersection(set(selected_symptoms)))
        disease_support[disease_code] = overlap
        similarity = overlap / len(rule_set) if rule_set else 0.0

        is_fired = rule_set.issubset(set(selected_symptoms))
        if is_fired:
            fired_fact = f"DIAG_{disease_code}"
            facts.add(fired_fact)
            fired_rules.append(rule_code)
            trace.append(
                f"Rule {rule_code} fired: semua gejala terpenuhi -> {fired_fact}"
            )

        results.append(
            {
                "rule": rule_code,
                "disease_code": disease_code,
                "disease_name": DISEASES[disease_code],
                "fired": is_fired,
                "matched_symptoms": overlap,
                "total_rule_symptoms": len(rule_set),
                "similarity": similarity,
            }
        )

    results.sort(key=lambda x: x["similarity"], reverse=True)

    if fired_rules:
        fired_results = [item for item in results if item["fired"]]
        diagnosis = fired_results[0]
        diagnosis_reason = (
            "Diagnosa berdasarkan forward chaining: rule lengkap terpenuhi."
        )
    elif results:
        diagnosis = results[0]
        diagnosis_reason = (
            "Tidak ada rule lengkap yang fired. Diagnosis diambil dari kandidat dengan "
            "dukungan gejala tertinggi (hasil chaining kandidat)."
        )
    else:
        diagnosis = None
        diagnosis_reason = "Data rule kosong."

    return diagnosis, diagnosis_reason, results, trace, facts


def collect_selected_symptoms(prefix: str) -> list[str]:
    selected_codes = []
    for code, description in SYMPTOMS.items():
        answer = st.radio(
            f"{code} - {description}",
            options=["Tidak", "Ya"],
            horizontal=True,
            key=f"{prefix}_{code}",
        )
        if answer == "Ya":
            selected_codes.append(code)
    return selected_codes


st.set_page_config(page_title="Sistem Pakar RBR - Gizi Buruk Balita", layout="wide")
st.title("Sistem Pakar RBR: Deteksi Gejala Gizi Buruk pada Balita")
st.write(
    "Aplikasi ini mengimplementasikan metode Rule Based Reasoning (RBR) berdasarkan rule pada laporan."
)
st.caption("Jawab pertanyaan gejala satu per satu dengan memilih Ya atau Tidak.")

with st.form("rbr_question_form"):
    st.subheader("Pertanyaan Gejala")
    selected = collect_selected_symptoms(prefix="rbr")
    submit = st.form_submit_button("Proses Diagnosa RBR", type="primary")

if submit:
    if not selected:
        st.warning("Pilih minimal satu gejala dengan jawaban Ya.")
    else:
        diagnosis, reason, all_results, trace, final_facts = rbr_inference(selected)

        st.subheader("Hasil Diagnosa")
        st.info(reason)

        if diagnosis:
            st.success(
                f"Diagnosis utama: {diagnosis['disease_code']} - {diagnosis['disease_name']} "
                f"(Rule {diagnosis['rule']}, Similarity: {diagnosis['similarity'] * 100:.2f}%)"
            )

        st.subheader("Detail Evaluasi Rule")
        for item in all_results:
            with st.container(border=True):
                st.write(
                    f"**{item['rule']}** -> {item['disease_code']} ({item['disease_name']})"
                )
                st.write(
                    f"Match gejala: {item['matched_symptoms']}/{item['total_rule_symptoms']} "
                    f"| Similarity: {item['similarity'] * 100:.2f}%"
                )
                st.write(f"Rule fired: {'Ya' if item['fired'] else 'Tidak'}")

        with st.expander("Jejak Forward Chaining"):
            for step in trace:
                st.write(f"- {step}")
            st.write(f"Fakta akhir: {', '.join(sorted(final_facts))}")

with st.expander("Lihat rule yang digunakan"):
    for rule_code, rule in RULES.items():
        disease_text = f"{rule['disease']} - {DISEASES[rule['disease']]}"
        symptoms_text = ", ".join([f"{s} ({SYMPTOMS[s]})" for s in rule["symptoms"]])
        st.write(f"**{rule_code}**: IF {symptoms_text} THEN {disease_text}")
