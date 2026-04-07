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

# Basis kasus gejala per penyakit (sesuai relasi laporan)
CASE_BASE = {
    "JP01": ["GP01", "GP02", "GP03", "GP04", "GP05", "GP06", "GP07", "GP08"],
    "JP02": ["GP09", "GP10", "GP11", "GP12"],
    "JP03": ["GP01", "GP13", "GP14", "GP15", "GP16"],
    "JP04": ["GP01", "GP17", "GP18", "GP19", "GP20", "GP21", "GP22", "GP23", "GP24", "GP25"],
}

# Bobot gejala
WEIGHTS = {
    "GP01": 3,
    "GP02": 1,
    "GP03": 1,
    "GP04": 5,
    "GP05": 3,
    "GP06": 5,
    "GP07": 3,
    "GP08": 5,
    "GP09": 5,
    "GP10": 5,
    "GP11": 3,
    "GP12": 5,
    "GP13": 1,
    "GP14": 3,
    "GP15": 3,
    "GP16": 3,
    "GP17": 5,
    "GP18": 3,
    "GP19": 1,
    "GP20": 1,
    "GP21": 3,
    "GP22": 3,
    "GP23": 3,
    "GP24": 3,
    "GP25": 3,
}


def weighted_similarity(selected_symptoms: list[str], disease_code: str) -> dict:
    selected_set = set(selected_symptoms)
    disease_symptoms = CASE_BASE[disease_code]

    numerator = sum(WEIGHTS[s] for s in disease_symptoms if s in selected_set)
    denominator = sum(WEIGHTS[s] for s in disease_symptoms)
    similarity = numerator / denominator if denominator else 0.0

    matched = [s for s in disease_symptoms if s in selected_set]

    return {
        "disease_code": disease_code,
        "disease_name": DISEASES[disease_code],
        "matched_symptoms": matched,
        "numerator": numerator,
        "denominator": denominator,
        "similarity": similarity,
    }


def forward_chain_candidates(selected_symptoms: list[str]):
    facts = set(selected_symptoms)
    trace = [f"Fakta awal: {', '.join(sorted(facts))}"]
    activated_candidates = set()

    # Forward chaining retrieval: GPxx -> kandidat penyakit JPxx
    changed = True
    while changed:
        changed = False
        for disease_code, symptoms in CASE_BASE.items():
            for symptom_code in symptoms:
                candidate_fact = f"CAND_{disease_code}"
                if symptom_code in facts and candidate_fact not in facts:
                    facts.add(candidate_fact)
                    activated_candidates.add(disease_code)
                    trace.append(
                        f"Inferensi: {symptom_code} memicu fakta {candidate_fact}"
                    )
                    changed = True

    return sorted(activated_candidates), trace, facts


def cbr_retrieve(selected_symptoms: list[str]):
    candidates, trace, final_facts = forward_chain_candidates(selected_symptoms)
    target_diseases = candidates if candidates else list(CASE_BASE.keys())
    results = [weighted_similarity(selected_symptoms, code) for code in target_diseases]
    results.sort(key=lambda x: x["similarity"], reverse=True)
    best = results[0] if results else None
    return best, results, candidates, trace, final_facts


def collect_selected_symptoms(prefix: str) -> list[str]:
    selected_codes = []
    cols = st.columns(2)
    for idx, (code, description) in enumerate(SYMPTOMS.items()):
        with cols[idx % 2]:
            checked = st.checkbox(
                f"{code} - {description}",
                value=False,
                key=f"{prefix}_{code}",
            )
            if checked:
                selected_codes.append(code)
    return selected_codes


st.set_page_config(page_title="Sistem Pakar CBR - Gizi Buruk Balita", layout="wide")
st.title("Sistem Pakar CBR: Deteksi Gejala Gizi Buruk pada Balita")
st.write(
    "Aplikasi ini mengimplementasikan metode Case Based Reasoning (CBR) "
    "dengan weighted similarity sesuai laporan."
)
st.caption("Centang gejala yang dialami balita, lalu klik tombol diagnosa.")

with st.form("cbr_question_form"):
    st.subheader("Pertanyaan Gejala")
    selected = collect_selected_symptoms(prefix="cbr")
    st.caption(f"Total gejala terpilih: {len(selected)}")
    submit = st.form_submit_button("Proses Diagnosa CBR", type="primary")

if submit:
    if not selected:
        st.warning("Pilih minimal satu gejala dengan jawaban Ya.")
    else:
        best, all_results, candidates, trace, final_facts = cbr_retrieve(selected)

        st.subheader("Hasil Diagnosa")
        if best:
            st.success(
                f"Diagnosis rekomendasi: {best['disease_code']} - {best['disease_name']} "
                f"(Similarity: {best['similarity'] * 100:.2f}%)"
            )
            c1, c2, c3 = st.columns(3)
            c1.metric("Kode Penyakit", best["disease_code"])
            c2.metric("Penyakit", best["disease_name"])
            c3.metric("Similarity", f"{best['similarity'] * 100:.2f}%")

        st.info(
            "Forward chaining aktif untuk tahap retrieve kandidat. "
            f"Kandidat penyakit teraktivasi: {', '.join(candidates) if candidates else 'Semua penyakit'}"
        )

        st.subheader("Ringkasan Perhitungan Similarity")
        summary_rows = []
        for item in all_results:
            matched_text = ", ".join(
                [f"{s}" for s in item["matched_symptoms"]]
            )
            summary_rows.append(
                {
                    "Penyakit": f"{item['disease_code']} ({item['disease_name']})",
                    "Numerator": item["numerator"],
                    "Denominator": item["denominator"],
                    "Similarity": f"{item['similarity'] * 100:.2f}%",
                    "Gejala Cocok": matched_text if matched_text else "-",
                }
            )
        st.dataframe(summary_rows, use_container_width=True, hide_index=True)

        with st.expander("Jejak Forward Chaining"):
            for step in trace:
                st.write(f"- {step}")
            st.write(f"Fakta akhir: {', '.join(sorted(final_facts))}")

with st.expander("Lihat data kasus lama dan bobot"):
    for disease_code, symptoms in CASE_BASE.items():
        st.write(f"**{disease_code} - {DISEASES[disease_code]}**")
        for symptom_code in symptoms:
            st.write(
                f"- {symptom_code} ({SYMPTOMS[symptom_code]}) | Bobot: {WEIGHTS[symptom_code]}"
            )
