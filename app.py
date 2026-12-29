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
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "TIKET MASUK TERPAKAI", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
            {"judul": "KARCIS PARKIR TERPAKAI", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
        ],
    },
    "Loket Motor": {
        "subtitle": "LOKET MOTOR",
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "TIKET MASUK TERPAKAI", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
            {"judul": "KARCIS PARKIR TERPAKAI", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Total"]},
        ],
    },
    "Campina": {
        "subtitle": "CAMPINA",
        "grid": (2, 4),  # 8 form per A4 (1 tabel)
        "sections": [
            {"judul": "PENJUALAN CAMPINA", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Cafe": {
        "subtitle": "CAFE",
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "PENJUALAN CAFE", "type": "summary", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "PLAYGROUND", "type": "summary", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Es Krim Pos 7": {
        "subtitle": "ES KRIM POS 7",
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "ES KRIM", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "JAJANAN", "type": "summary", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Loker": {
        "subtitle": "LOKER",
        "grid": (2, 4),  # 8 form per A4 (1 tabel)
        "sections": [
            {"judul": "SEWA LOKER", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Ban": {
        "subtitle": "BAN",
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "SEWA BAN", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA PERAHU", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA TIKAR", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {
                "judul": "PENJUALAN",
                "type": "matrix",
                "rows": [
                    "Ban Anak",
                    "Rompi",
                    "Kacamata Biasa",
                    "Kacamata Tempat",
                    "Jumlah",
                ],
            },
        ],
    },
    "Gazebo": {
        "subtitle": "GAZEBO",
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "SEWA GAZEBO", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "TAMBAHAN SEWA", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
    "Kantin Belakang": {
        "subtitle": "KANTIN BELAKANG",
        "grid": (2, 2),  # 4 form per A4
        "sections": [
            {"judul": "PENJUALAN", "type": "summary", "has_qty": False, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA TIKAR", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
            {"judul": "SEWA KARAOKE", "type": "summary", "has_qty": True, "rows": ["Cash", "QRIS", "Jumlah"]},
        ],
    },
}


def draw_single_form(c, x, y, w, h, divisi, cfg, custom_subtitle=None):
    pad_x = 10
    pad_top = 12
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

    is_large = h > 300      # 4 per A4
    is_compact = h < 220   # 8 per A4 (Campina, Loker)

    brand_sz = 9.0 if is_large else (7.6 if is_compact else 8.2)
    sub_sz = 11.2 if is_large else (9.0 if is_compact else 9.8)
    meta_sz = 8.2 if is_large else (6.9 if is_compact else 7.4)

    # Header 2 baris: KAUMPANDAK CITY WATERPARK + Nama Divisi
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", brand_sz)
    c.drawCentredString(x + w / 2, cur_y, "KAUMPANDAK CITY WATERPARK")
    cur_y -= (brand_sz + 3.0)

    subtitle = custom_subtitle.strip() if custom_subtitle else cfg["subtitle"]
    c.setFont("Helvetica-Bold", sub_sz)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawCentredString(x + w / 2, cur_y, subtitle.upper())
    c.setFillColor(colors.black)
    cur_y -= 7.5

    c.setStrokeColor(colors.black)
    c.setLineWidth(0.9)
    c.line(inner_x, cur_y, inner_x + inner_w, cur_y)
    cur_y -= (13 if is_large else 10)

    # Tanggal & Petugas
    c.setFont("Helvetica", meta_sz)
    c.drawString(inner_x, cur_y, "Tanggal: __________________")
    c.drawRightString(inner_x + inner_w, cur_y, "Petugas: __________________")
    cur_y -= (10 if is_large else 7)

    sections = cfg["sections"]
    has_grand_total = len(sections) > 1

    bottom_pad = 10
    row_tot_h = (22 if is_large else 17) if has_grand_total else 0
    hdr_tot_h = (13 if is_large else 11) if has_grand_total else 0
    total_block_h = (hdr_tot_h + row_tot_h * 2) if has_grand_total else 0
    gap_before_total = (8 if is_large else 4) if has_grand_total else 0
    available_h = max(40, cur_y - (y + bottom_pad + total_block_h + gap_before_total))

    total_rows = sum(len(s["rows"]) for s in sections)
    total_headers = len(sections) * 2
    total_gaps = max(len(sections) - 1, 0)

    units = (total_rows * 1.0) + (total_headers * 0.72) + (total_gaps * 0.36)
    max_row_h = 26.0 if is_compact else 25.0
    row_h = min(max_row_h, max(9.0, available_h / max(units, 1)))
    sec_h = min(18.0, max(10.5, row_h * 0.76))
    col_hdr_h = min(16.5, max(10.0, row_h * 0.72))
    gap_h = min(10.0, max(3.5, row_h * 0.36))

    for idx, sec in enumerate(sections):
        judul = sec["judul"]
        sec_type = sec.get("type", "summary")
        rows = sec["rows"]

        # Judul Section
        c.setFillColor(colors.HexColor("#E5E7EB"))
        c.setStrokeColor(colors.black)
        c.setLineWidth(0.6)
        c.rect(inner_x, cur_y - sec_h, inner_w, sec_h, fill=1, stroke=1)

        c.setFillColor(colors.black)
        sec_font = 8.4 if is_large else 7.2
        c.setFont("Helvetica-Bold", sec_font)
        c.drawString(inner_x + 4, cur_y - sec_h + (sec_h - (sec_font * 0.72)) / 2, judul)
        cur_y -= sec_h

        if sec_type == "matrix":
            col_item_w = inner_w * 0.34
            col_qty_w = inner_w * 0.14
            col_pay_w = (inner_w - col_item_w - col_qty_w) / 2

            c.setFillColor(colors.HexColor("#F8FAFC"))
            c.rect(inner_x, cur_y - col_hdr_h, inner_w, col_hdr_h, fill=1, stroke=1)
            c.setFillColor(colors.black)
            hdr_font = 7.6 if is_large else 6.6
            c.setFont("Helvetica-Bold", hdr_font)
            hdr_y = cur_y - col_hdr_h + (col_hdr_h - (hdr_font * 0.72)) / 2

            x1 = inner_x + col_item_w
            x2 = x1 + col_qty_w
            x3 = x2 + col_pay_w

            c.drawString(inner_x + 4, hdr_y, "Item")
            c.line(x1, cur_y, x1, cur_y - col_hdr_h)
            c.drawCentredString(x1 + col_qty_w / 2, hdr_y, "Qty")
            c.line(x2, cur_y, x2, cur_y - col_hdr_h)
            c.drawCentredString(x2 + col_pay_w / 2, hdr_y, "Cash (Rp)")
            c.line(x3, cur_y, x3, cur_y - col_hdr_h)
            c.drawCentredString(x3 + col_pay_w / 2, hdr_y, "QRIS (Rp)")
            cur_y -= col_hdr_h

            for r_name in rows:
                is_total = r_name.strip().lower() in ("total", "jumlah")
                c.setFillColor(colors.HexColor("#F3F4F6") if is_total else colors.white)
                c.rect(inner_x, cur_y - row_h, inner_w, row_h, fill=1, stroke=1)

                c.setFillColor(colors.black)
                font_sz = 8.4 if is_large else 7.1
                c.setFont("Helvetica-Bold" if is_total else "Helvetica", font_sz)
                r_y = cur_y - row_h + (row_h - (font_sz * 0.72)) / 2
                c.drawString(inner_x + 4, r_y, r_name)

                for vx in (x1, x2, x3):
                    c.line(vx, cur_y, vx, cur_y - row_h)

                cur_y -= row_h
        else:
            has_qty = sec.get("has_qty", False)
            if has_qty:
                col_label_w = inner_w * 0.22
                col_qty_w = inner_w * 0.14
                col_amt_w = inner_w - col_label_w - col_qty_w
            else:
                col_label_w = inner_w * 0.30
                col_qty_w = 0
                col_amt_w = inner_w - col_label_w

            c.setFillColor(colors.HexColor("#F8FAFC"))
            c.rect(inner_x, cur_y - col_hdr_h, inner_w, col_hdr_h, fill=1, stroke=1)
            c.setFillColor(colors.black)
            hdr_font = 7.8 if is_large else 6.8
            c.setFont("Helvetica-Bold", hdr_font)
            hdr_y = cur_y - col_hdr_h + (col_hdr_h - (hdr_font * 0.72)) / 2
            c.drawString(inner_x + 4, hdr_y, "Keterangan")
            c.line(inner_x + col_label_w, cur_y, inner_x + col_label_w, cur_y - col_hdr_h)
            if has_qty:
                c.drawCentredString(inner_x + col_label_w + col_qty_w / 2, hdr_y, "Qty")
                c.line(inner_x + col_label_w + col_qty_w, cur_y, inner_x + col_label_w + col_qty_w, cur_y - col_hdr_h)
                c.drawCentredString(inner_x + col_label_w + col_qty_w + col_amt_w / 2, hdr_y, "Jumlah (Rp)")
            else:
                c.drawCentredString(inner_x + col_label_w + col_amt_w / 2, hdr_y, "Jumlah (Rp)")
            cur_y -= col_hdr_h

            for r_name in rows:
                is_total = r_name.strip().lower() in ("total", "jumlah")
                c.setFillColor(colors.HexColor("#F3F4F6") if is_total else colors.white)
                c.rect(inner_x, cur_y - row_h, inner_w, row_h, fill=1, stroke=1)

                c.setFillColor(colors.black)
                font_sz = 8.6 if is_large else 7.6
                c.setFont("Helvetica-Bold" if is_total else "Helvetica", font_sz)
                r_y = cur_y - row_h + (row_h - (font_sz * 0.72)) / 2
                c.drawString(inner_x + 4, r_y, r_name)

                c.line(inner_x + col_label_w, cur_y, inner_x + col_label_w, cur_y - row_h)
                if has_qty:
                    c.line(inner_x + col_label_w + col_qty_w, cur_y, inner_x + col_label_w + col_qty_w, cur_y - row_h)
                    c.setFont("Helvetica-Oblique", 7.2)
                    c.setFillColor(colors.HexColor("#6B7280"))
                    c.drawString(inner_x + col_label_w + col_qty_w + 4, r_y, "Rp")
                    c.setFillColor(colors.black)
                else:
                    c.setFont("Helvetica-Oblique", 7.2)
                    c.setFillColor(colors.HexColor("#6B7280"))
                    c.drawString(inner_x + col_label_w + 4, r_y, "Rp")
                    c.setFillColor(colors.black)

                cur_y -= row_h

        if idx < len(sections) - 1:
            cur_y -= gap_h

    # TOTAL KESELURUHAN 2 baris: (TOTAL CASH | TOTAL QRIS) lalu (JUMLAH KESELURUHAN full-width)
    if has_grand_total:
        block_y = max(y + bottom_pad, cur_y - gap_before_total - total_block_h)
        y_jml = block_y
        y_pay = block_y + row_tot_h
        y_hdr = y_pay + row_tot_h

        c.setStrokeColor(colors.black)
        c.setLineWidth(0.8)

        # Header Cash | QRIS
        c.setFillColor(colors.HexColor("#CBD5E1"))
        c.rect(inner_x, y_hdr, inner_w, hdr_tot_h, fill=1, stroke=1)
        mid_x = inner_x + inner_w / 2
        c.line(mid_x, y_hdr, mid_x, y_hdr + hdr_tot_h)

        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 7.4)
        c.drawCentredString(inner_x + inner_w * 0.25, y_hdr + 3.4, "TOTAL CASH")
        c.drawCentredString(inner_x + inner_w * 0.75, y_hdr + 3.4, "TOTAL QRIS")

        # Kotak isian Cash & QRIS
        c.setFillColor(colors.white)
        c.rect(inner_x, y_pay, inner_w, row_tot_h, fill=1, stroke=1)
        c.line(mid_x, y_pay, mid_x, y_pay + row_tot_h)

        c.setFont("Helvetica-Oblique", 7.5)
        c.setFillColor(colors.HexColor("#6B7280"))
        c.drawString(inner_x + 4, y_pay + (row_tot_h - 5.4) / 2, "Rp")
        c.drawString(mid_x + 4, y_pay + (row_tot_h - 5.4) / 2, "Rp")

        # Baris Jumlah Keseluruhan (full width)
        c.setFillColor(colors.HexColor("#E2E8F0"))
        c.rect(inner_x, y_jml, inner_w, row_tot_h, fill=1, stroke=1)
        split_jml = inner_x + inner_w * 0.42
        c.line(split_jml, y_jml, split_jml, y_jml + row_tot_h)

        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 7.8)
        c.drawString(inner_x + 4, y_jml + (row_tot_h - 5.6) / 2, "JUMLAH KESELURUHAN")
        c.setFont("Helvetica-BoldOblique", 7.5)
        c.setFillColor(colors.HexColor("#475569"))
        c.drawString(split_jml + 4, y_jml + (row_tot_h - 5.4) / 2, "Rp")


def generate_pdf_bytes(divisi, cfg, jumlah_halaman=1, custom_subtitle=None):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    page_w, page_h = A4

    cols, rows = cfg.get("grid", (2, 2))
    # Margin kertas 0, grid diposisikan rata tengah di halaman A4
    gap_x = 0
    gap_y = 0

    cell_w = page_w / cols
    cell_h = page_h / rows
    grid_w = cols * cell_w
    grid_h = rows * cell_h
    offset_x = (page_w - grid_w) / 2
    offset_y = (page_h - grid_h) / 2

    for _ in range(jumlah_halaman):
        for r in range(rows):
            for col in range(cols):
                x = offset_x + col * (cell_w + gap_x)
                y = page_h - offset_y - (r + 1) * cell_h - r * gap_y
                draw_single_form(c, x, y, cell_w, cell_h, divisi, cfg, custom_subtitle)
        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer.getvalue()


def render_pdf_preview_images(pdf_bytes, max_pages=3, scale=1.5):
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


st.title("🧾 Generator Form Closingan — Kaumpandak City Waterpark")
st.caption("Margin 0 & rata tengah A4 | Campina & Loker (8/A4), divisi lainnya (4/A4)")

col_ctrl, col_preview = st.columns([1, 1.35])

with col_ctrl:
    divisi_names = list(DIVISI_CONFIG.keys())
    selected_divisi = st.selectbox("Pilih Divisi", divisi_names)
    cfg = DIVISI_CONFIG[selected_divisi]
    cols_g, rows_g = cfg["grid"]
    per_page = cols_g * rows_g

    custom_subtitle = st.text_input("Nama Divisi di Header", value=cfg["subtitle"])
    jumlah_halaman = st.number_input(
        f"Jumlah Lembar A4 (1 lembar = {per_page} form)",
        min_value=1,
        max_value=30,
        value=1,
        step=1
    )

    st.subheader("Rincian Bagian di Form")
    st.caption(f"Grid: **{cols_g} × {rows_g} = {per_page} form per halaman A4** (Margin 0, rata tengah)")
    for sec in cfg["sections"]:
        if sec.get("type") == "matrix":
            st.markdown(f"- **{sec['judul']}** → `{' / '.join(sec['rows'])}` (Qty, Cash, QRIS)")
        else:
            qty_badge = " + Kolom Qty" if sec.get("has_qty") else ""
            st.markdown(f"- **{sec['judul']}** → `{' - '.join(sec['rows'])}{qty_badge}`")

    pdf_bytes = generate_pdf_bytes(
        divisi=selected_divisi,
        cfg=cfg,
        jumlah_halaman=int(jumlah_halaman),
        custom_subtitle=custom_subtitle
    )
    filename = f"Formulir_Closing_{selected_divisi.replace(' ', '_')}.pdf"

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
            st.image(img, caption=f"Halaman {page_num} (A4 - {per_page} Form)", use_container_width=True)
