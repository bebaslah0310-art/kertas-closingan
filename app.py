import io
import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Generator Form Closingan - KCW",
    page_icon="🧾",
    layout="wide"
)

# ==========================================
# STRUKTUR ITEM PER DIVISI
# ==========================================
DIVISI_CONFIG = {
    "Loket Mobil": {
        "subtitle": "FORM CLOSING LOKET MOBIL",
        "mode": "loket",
        "sections": [
            {"judul": "TIKET MASUK TERPAKAI", "rows": ["Cash", "QRIS", "Total"]},
            {"judul": "KARCIS PARKIR TERPAKAI", "rows": ["Cash", "QRIS", "Total"]},
        ],
    },
    "Loket Motor": {
        "subtitle": "FORM CLOSING LOKET MOTOR",
        "mode": "loket",
        "sections": [
            {"judul": "TIKET MASUK TERPAKAI", "rows": ["Cash", "QRIS", "Total"]},
            {"judul": "KARCIS PARKIR TERPAKAI", "rows": ["Cash", "QRIS", "Total"]},
        ],
    },
    "Campina": {
        "subtitle": "FORM CLOSING CAMPINA",
        "mode": "qty_cash_qris_jumlah",
        "sections": [
            {"judul": "PENJUALAN CAMPINA", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Cafe": {
        "subtitle": "FORM CLOSING CAFE",
        "mode": "cash_qris_jumlah",
        "sections": [
            {"judul": "PENJUALAN CAFE", "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "PLAYGROUND", "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Es Krim Pos 7": {
        "subtitle": "FORM CLOSING ES KRIM POS 7",
        "mode": "qty_cash_qris_jumlah",
        "sections": [
            {"judul": "ES KRIM", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
            {"judul": "JAJANAN", "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Loker": {
        "subtitle": "FORM CLOSING LOKER",
        "mode": "qty_cash_qris_jumlah",
        "sections": [
            {"judul": "SEWA LOKER", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Ban": {
        "subtitle": "FORM CLOSING BAN",
        "mode": "ban",
        "sections": [
            {"judul": "SEWA BAN", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA PERAHU", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA TIKAR", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
            {
                "judul": "PENJUALAN (BAN ANAK - ROMPI - KACAMATA BIASA - KACAMATA TEMPAT)",
                "rows": ["Qty", "Cash", "QRIS", "Jumlah"],
            },
        ],
    },
    "Gazebo": {
        "subtitle": "FORM CLOSING GAZEBO",
        "mode": "qty_cash_qris_jumlah",
        "sections": [
            {"judul": "SEWA GAZEBO", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
            {"judul": "TAMBAHAN SEWA", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Kantin Belakang": {
        "subtitle": "FORM CLOSING KANTIN BELAKANG",
        "mode": "kantin",
        "sections": [
            {"judul": "PENJUALAN", "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA TIKAR", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA KARAOKE", "rows": ["Qty", "Cash", "QRIS", "Jumlah"]},
        ],
    },
}


# ==========================================
# FUNGSI GAMBAR 1 FORM (GRID 6 PER A4)
# ==========================================
def draw_single_form(c, x, y, w, h, divisi, cfg, custom_subtitle=None):
    pad_x = 8
    pad_top = 10
    inner_x = x + pad_x
    inner_w = w - (pad_x * 2)

    # Garis potong putus-putus
    c.saveState()
    c.setStrokeColor(colors.HexColor("#999999"))
    c.setDash(3, 3)
    c.setLineWidth(0.6)
    c.rect(x, y, w, h)
    c.restoreState()

    cur_y = y + h - pad_top

    # Header Judul
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 9.8)
    c.drawCentredString(x + w / 2, cur_y, "FORM CLOSING")
    cur_y -= 10.5

    subtitle = custom_subtitle.strip() if custom_subtitle else cfg["subtitle"]
    c.setFont("Helvetica-Bold", 7.8)
    c.drawCentredString(x + w / 2, cur_y, subtitle.upper())
    cur_y -= 8

    c.setStrokeColor(colors.black)
    c.setLineWidth(0.8)
    c.line(inner_x, cur_y, inner_x + inner_w, cur_y)
    cur_y -= 10

    # Tanggal & Petugas
    c.setFont("Helvetica", 7.0)
    c.drawString(inner_x, cur_y, "Tanggal: ___________________")
    c.drawRightString(inner_x + inner_w, cur_y, "Petugas: ___________________")
    cur_y -= 9

    # Hitung tinggi tabel agar muat proporsional
    footer_h = 18
    available_h = cur_y - (y + footer_h + 4)

    sections = cfg["sections"]
    total_rows = sum(len(s["rows"]) for s in sections)
    total_headers = len(sections)
    total_gaps = max(len(sections) - 1, 0)

    # Estimasi unit tinggi
    units = (total_rows * 1.0) + (total_headers * 1.15) + (total_gaps * 0.45)
    row_h = min(13.0, max(8.6, available_h / max(units, 1)))
    hdr_h = row_h * 1.12
    gap_h = row_h * 0.42

    for idx, sec in enumerate(sections):
        judul = sec["judul"]
        rows = sec["rows"]

        # Judul Section
        c.setFillColor(colors.HexColor("#E5E7EB"))
        c.setStrokeColor(colors.black)
        c.setLineWidth(0.55)
        c.rect(inner_x, cur_y - hdr_h, inner_w, hdr_h, fill=1, stroke=1)

        c.setFillColor(colors.black)
        # Jika judul panjang (seperti Penjualan Ban), kecilkan font sedikit
        title_font = 6.0 if len(judul) > 38 else 6.9
        c.setFont("Helvetica-Bold", title_font)
        text_y = cur_y - hdr_h + (hdr_h - (title_font - 1)) / 2
        c.drawString(inner_x + 3.5, text_y, judul)
        cur_y -= hdr_h

        # Kolom: Keterangan (52%) | Isian / Nilai (48%)
        col1_w = inner_w * 0.52
        col2_w = inner_w - col1_w

        for r_name in rows:
            is_total = r_name.strip().lower() in ("total", "jumlah")
            c.setFillColor(colors.HexColor("#F3F4F6") if is_total else colors.white)
            c.rect(inner_x, cur_y - row_h, inner_w, row_h, fill=1, stroke=1)

            c.setLineWidth(0.55)
            c.line(inner_x + col1_w, cur_y, inner_x + col1_w, cur_y - row_h)

            c.setFillColor(colors.black)
            c.setFont("Helvetica-Bold" if is_total else "Helvetica", 6.8)
            r_y = cur_y - row_h + (row_h - 5.5) / 2
            c.drawString(inner_x + 4, r_y, r_name)

            # Hint kecil di kanan untuk membedakan Qty vs Rp
            if r_name == "Qty":
                c.setFont("Helvetica-Oblique", 5.8)
                c.setFillColor(colors.HexColor("#6B7280"))
                c.drawRightString(inner_x + inner_w - 4, r_y, "pcs")
                c.setFillColor(colors.black)
            elif r_name in ("Cash", "QRIS", "Total", "Jumlah"):
                c.setFont("Helvetica-Oblique", 5.8)
                c.setFillColor(colors.HexColor("#6B7280"))
                c.drawRightString(inner_x + inner_w - 4, r_y, "Rp")
                c.setFillColor(colors.black)

            cur_y -= row_h

        if idx < len(sections) - 1:
            cur_y -= gap_h

    # Footer: TOTAL KESELURUHAN
    box_h = 15
    box_y = y + 5
    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.8)
    c.rect(inner_x, box_y, inner_w, box_h, fill=1, stroke=1)

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 7.4)
    c.drawString(inner_x + 4, box_y + 4.4, "TOTAL KESELURUHAN")
    c.line(inner_x + col1_w, box_y, inner_x + col1_w, box_y + box_h)
    c.setFont("Helvetica-Oblique", 6.2)
    c.drawRightString(inner_x + inner_w - 4, box_y + 4.6, "Rp")


def generate_pdf_bytes(divisi, cfg, jumlah_halaman=1, custom_subtitle=None):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    page_w, page_h = A4

    margin_x = 16
    margin_y = 16
    gap_x = 7
    gap_y = 7

    cols = 2
    rows = 3
    cell_w = (page_w - (2 * margin_x) - gap_x) / cols
    cell_h = (page_h - (2 * margin_y) - (2 * gap_y)) / rows

    for _ in range(jumlah_halaman):
        for r in range(rows):
            for col in range(cols):
                x = margin_x + col * (cell_w + gap_x)
                y = page_h - margin_y - (r + 1) * cell_h - r * gap_y
                draw_single_form(c, x, y, cell_w, cell_h, divisi, cfg, custom_subtitle)
        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer.getvalue()


# ==========================================
# UI STREAMLIT
# ==========================================
st.title("🧾 Generator Form Closingan — Kaum Pandak City Waterpark")
st.caption("Template otomatis 6 form per halaman A4 sesuai rincian masing-masing divisi")

col1, col2 = st.columns([1.2, 1])

with col1:
    divisi_names = list(DIVISI_CONFIG.keys())
    selected_divisi = st.selectbox("Pilih Divisi", divisi_names)
    cfg = DIVISI_CONFIG[selected_divisi]

    custom_subtitle = st.text_input("Judul / Subjudul Form", value=cfg["subtitle"])
    jumlah_halaman = st.number_input(
        "Jumlah Lembar A4 (1 lembar = 6 form)",
        min_value=1,
        max_value=30,
        value=1,
        step=1
    )

with col2:
    st.subheader("Rincian Bagian di Form")
    for sec in cfg["sections"]:
        st.markdown(f"- **{sec['judul']}** → `{' - '.join(sec['rows'])}`")

    pdf_bytes = generate_pdf_bytes(
        divisi=selected_divisi,
        cfg=cfg,
        jumlah_halaman=int(jumlah_halaman),
        custom_subtitle=custom_subtitle
    )
    filename = f"Closingan_{selected_divisi.replace(' ', '_')}.pdf"

    st.download_button(
        label=f"📥 Download {filename}",
        data=pdf_bytes,
        file_name=filename,
        mime="application/pdf",
        type="primary",
        use_container_width=True
    )
