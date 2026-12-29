import io
import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas

st.set_page_config(
    page_title="Generator Form Closingan - KCW",
    page_icon="🧾",
    layout="wide"
)

DIVISI_CONFIG = {
    "Loket Mobil": {
        "subtitle": "LOKET MOBIL",
        "sections": [
            {"judul": "TIKET MASUK TERPAKAI", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
            {"judul": "KARCIS PARKIR TERPAKAI", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
        ],
    },
    "Loket Motor": {
        "subtitle": "LOKET MOTOR",
        "sections": [
            {"judul": "TIKET MASUK TERPAKAI", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
            {"judul": "KARCIS PARKIR TERPAKAI", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
        ],
    },
    "Campina": {
        "subtitle": "CAMPINA",
        "sections": [
            {"judul": "PENJUALAN CAMPINA", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Cafe": {
        "subtitle": "CAFE",
        "sections": [
            {"judul": "PENJUALAN CAFE", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "PLAYGROUND", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Es Krim Pos 7": {
        "subtitle": "ES KRIM POS 7",
        "sections": [
            {"judul": "ES KRIM", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "JAJANAN", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Loker": {
        "subtitle": "LOKER",
        "sections": [
            {"judul": "SEWA LOKER", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Ban": {
        "subtitle": "BAN",
        "sections": [
            {"judul": "SEWA BAN", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA PERAHU", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA TIKAR", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {
                "judul": "PENJUALAN (BAN ANAK - ROMPI - KACAMATA BIASA - KACAMATA TEMPAT)",
                "has_qty": True,
                "rows": ["Cash", "QRIS", "Jumlah"],
            },
        ],
    },
    "Gazebo": {
        "subtitle": "GAZEBO",
        "sections": [
            {"judul": "SEWA GAZEBO", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "TAMBAHAN SEWA", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Kantin Belakang": {
        "subtitle": "KANTIN BELAKANG",
        "sections": [
            {"judul": "PENJUALAN", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA TIKAR", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA KARAOKE", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
}


def draw_single_form(c, x, y, w, h, divisi, cfg, custom_subtitle=None):
    pad_x = 8
    pad_top = 11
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

    # Header tanpa dobel "FORM CLOSING"
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 10.2)
    c.drawCentredString(x + w / 2, cur_y, "FORM CLOSING")
    cur_y -= 11

    subtitle = custom_subtitle.strip() if custom_subtitle else cfg["subtitle"]
    c.setFont("Helvetica-Bold", 8.6)
    c.setFillColor(colors.HexColor("#1F2937"))
    c.drawCentredString(x + w / 2, cur_y, subtitle.upper())
    c.setFillColor(colors.black)
    cur_y -= 7.5

    c.setStrokeColor(colors.black)
    c.setLineWidth(0.8)
    c.line(inner_x, cur_y, inner_x + inner_w, cur_y)
    cur_y -= 12

    # Tanggal & Petugas
    c.setFont("Helvetica", 7.4)
    c.drawString(inner_x, cur_y, "Tanggal: _________________")
    c.drawRightString(inner_x + inner_w, cur_y, "Petugas: _________________")
    cur_y -= 9

    sections = cfg["sections"]
    total_rows = sum(len(s["rows"]) for s in sections)
    total_headers = len(sections) * 2
    total_gaps = max(len(sections) - 1, 0)

    bottom_pad = 10
    total_box_h = 20
    gap_before_total = 6
    available_h = cur_y - (y + bottom_pad + total_box_h + gap_before_total)

    units = (total_rows * 1.0) + (total_headers * 0.72) + (total_gaps * 0.42)
    row_h = min(23.0, max(10.5, available_h / max(units, 1)))
    sec_h = min(15.0, row_h * 0.78)
    col_hdr_h = min(14.5, row_h * 0.74)
    gap_h = min(8.5, row_h * 0.38)

    for idx, sec in enumerate(sections):
        judul = sec["judul"]
        has_qty = sec["has_qty"]
        rows = sec["rows"]

        # Judul Section
        c.setFillColor(colors.HexColor("#E5E7EB"))
        c.setStrokeColor(colors.black)
        c.setLineWidth(0.6)
        c.rect(inner_x, cur_y - sec_h, inner_w, sec_h, fill=1, stroke=1)

        c.setFillColor(colors.black)
        title_font = 5.6 if len(judul) > 42 else 7.2
        c.setFont("Helvetica-Bold", title_font)
        c.drawString(inner_x + 4, cur_y - sec_h + (sec_h - (title_font * 0.72)) / 2, judul)
        cur_y -= sec_h

        # Lebar kolom (Qty terpisah untuk Loket Mobil/Motor & divisi lain yang pakai Qty)
        if has_qty:
            col_label_w = inner_w * 0.24
            col_qty_w = inner_w * 0.16
            col_amt_w = inner_w - col_label_w - col_qty_w
        else:
            col_label_w = inner_w * 0.34
            col_qty_w = 0
            col_amt_w = inner_w - col_label_w

        # Header Kolom
        c.setFillColor(colors.HexColor("#F8FAFC"))
        c.rect(inner_x, cur_y - col_hdr_h, inner_w, col_hdr_h, fill=1, stroke=1)
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 6.8)
        hdr_y = cur_y - col_hdr_h + (col_hdr_h - 5.0) / 2
        c.drawString(inner_x + 4, hdr_y, "Keterangan")
        c.line(inner_x + col_label_w, cur_y, inner_x + col_label_w, cur_y - col_hdr_h)
        if has_qty:
            c.drawCentredString(inner_x + col_label_w + col_qty_w / 2, hdr_y, "Qty")
            c.line(inner_x + col_label_w + col_qty_w, cur_y, inner_x + col_label_w + col_qty_w, cur_y - col_hdr_h)
            c.drawCentredString(inner_x + col_label_w + col_qty_w + col_amt_w / 2, hdr_y, "Jumlah (Rp)")
        else:
            c.drawCentredString(inner_x + col_label_w + col_amt_w / 2, hdr_y, "Jumlah (Rp)")
        cur_y -= col_hdr_h

        # Baris Cash / QRIS / Total / Jumlah
        for r_name in rows:
            is_total = r_name.strip().lower() in ("total", "jumlah")
            c.setFillColor(colors.HexColor("#F3F4F6") if is_total else colors.white)
            c.rect(inner_x, cur_y - row_h, inner_w, row_h, fill=1, stroke=1)

            c.setFillColor(colors.black)
            font_sz = 7.6 if row_h >= 15 else 6.8
            c.setFont("Helvetica-Bold" if is_total else "Helvetica", font_sz)
            r_y = cur_y - row_h + (row_h - (font_sz * 0.72)) / 2
            c.drawString(inner_x + 4, r_y, r_name)

            c.line(inner_x + col_label_w, cur_y, inner_x + col_label_w, cur_y - row_h)
            if has_qty:
                c.line(inner_x + col_label_w + col_qty_w, cur_y, inner_x + col_label_w + col_qty_w, cur_y - row_h)
                c.setFont("Helvetica-Oblique", 6.5)
                c.setFillColor(colors.HexColor("#6B7280"))
                c.drawString(inner_x + col_label_w + col_qty_w + 4, r_y, "Rp")
                c.setFillColor(colors.black)
            else:
                c.setFont("Helvetica-Oblique", 6.5)
                c.setFillColor(colors.HexColor("#6B7280"))
                c.drawString(inner_x + col_label_w + 4, r_y, "Rp")
                c.setFillColor(colors.black)

            cur_y -= row_h

        if idx < len(sections) - 1:
            cur_y -= gap_h

    # TOTAL KESELURUHAN tepat di bawah tabel terakhir
    cur_y -= gap_before_total
    box_h = min(21.0, max(16.0, row_h * 0.9))
    split_x = inner_x + inner_w * 0.40
    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.8)
    c.rect(inner_x, cur_y - box_h, inner_w, box_h, fill=1, stroke=1)
    c.line(split_x, cur_y, split_x, cur_y - box_h)

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 7.4)
    t_y = cur_y - box_h + (box_h - 5.4) / 2
    c.drawString(inner_x + 4, t_y, "TOTAL KESELURUHAN")
    c.setFont("Helvetica-BoldOblique", 7.0)
    c.drawString(split_x + 4, t_y, "Rp")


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


def render_pdf_preview_images(pdf_bytes, max_pages=3, scale=1.5):
    """Render halaman PDF menjadi PIL Image untuk preview di Streamlit."""
    images = []
    try:
        import pypdfium2 as pdfium
        pdf = pdfium.PdfDocument(pdf_bytes)
        num_pages = min(len(pdf), max_pages)
        for i in range(num_pages):
            page = pdf[i]
            bitmap = page.render(scale=scale)
            pil_img = bitmap.to_pil()
            images.append((i + 1, pil_img))
        return images, len(pdf), None
    except Exception as exc:
        return [], 0, str(exc)


st.title("🧾 Generator Form Closingan — Kaum Pandak City Waterpark")
st.caption("Template otomatis 6 form per halaman A4 dengan preview sebelum download")

col_ctrl, col_preview = st.columns([1, 1.35])

with col_ctrl:
    divisi_names = list(DIVISI_CONFIG.keys())
    selected_divisi = st.selectbox("Pilih Divisi", divisi_names)
    cfg = DIVISI_CONFIG[selected_divisi]

    custom_subtitle = st.text_input("Nama Divisi di Header", value=cfg["subtitle"])
    jumlah_halaman = st.number_input(
        "Jumlah Lembar A4 (1 lembar = 6 form)",
        min_value=1,
        max_value=30,
        value=1,
        step=1
    )

    st.subheader("Rincian Bagian di Form")
    for sec in cfg["sections"]:
        qty_badge = " + Kolom Qty" if sec["has_qty"] else ""
        st.markdown(f"- **{sec['judul']}** → `{' - '.join(sec['rows'])}{qty_badge}`")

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

with col_preview:
    st.subheader("Preview Sebelum Download")
    preview_images, total_pages, err = render_pdf_preview_images(pdf_bytes, max_pages=3, scale=1.5)

    if err:
        st.warning(
            f"Preview gambar belum bisa dirender ({err}). Pastikan `pypdfium2` dan `pillow` ada di `requirements.txt`."
        )
    else:
        if total_pages > len(preview_images):
            st.caption(f"Menampilkan {len(preview_images)} dari {total_pages} halaman A4.")
        for page_num, img in preview_images:
            st.image(img, caption=f"Halaman {page_num} (A4 - 6 Form)", use_container_width=True)
