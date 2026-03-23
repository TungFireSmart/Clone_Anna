import argparse
import re
from pathlib import Path
from datetime import datetime
import mysql.connector
from docx import Document


def to_vn_words(n: int) -> str:
    if n == 0:
        return 'Không đồng'
    dv = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín']

    def read_triple(num, full=False):
        tr = num // 100
        ch = (num % 100) // 10
        dvv = num % 10
        parts = []
        if full or tr > 0:
            parts.append(dv[tr] + ' trăm')
        if ch > 1:
            parts.append(dv[ch] + ' mươi')
            if dvv == 1:
                parts.append('mốt')
            elif dvv == 5:
                parts.append('lăm')
            elif dvv > 0:
                parts.append(dv[dvv])
        elif ch == 1:
            parts.append('mười')
            if dvv == 5:
                parts.append('lăm')
            elif dvv > 0:
                parts.append(dv[dvv])
        elif ch == 0 and dvv > 0:
            if tr > 0 or full:
                parts.append('lẻ')
            parts.append(dv[dvv])
        return ' '.join(parts).strip()

    units = ['', ' nghìn', ' triệu', ' tỷ', ' nghìn tỷ', ' triệu tỷ']
    chunks = []
    x = int(n)
    while x > 0:
        chunks.append(x % 1000)
        x //= 1000

    texts = []
    for i in range(len(chunks) - 1, -1, -1):
        c = chunks[i]
        if c == 0:
            continue
        full = i < len(chunks) - 1 and chunks[i + 1] != 0
        part = read_triple(c, full=full)
        texts.append(part + units[i])

    sentence = ' '.join(texts).strip()
    sentence = re.sub(r'\s+', ' ', sentence)
    return sentence[:1].upper() + sentence[1:] + ' đồng'


def replace_all(doc, values):
    def replace_in_paragraph(p):
        text = p.text
        new_text = text
        for k, v in values.items():
            new_text = new_text.replace(k, v or '')
        if new_text != text:
            p.text = new_text

    for p in doc.paragraphs:
        replace_in_paragraph(p)
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    replace_in_paragraph(p)


def parse_goods(noi_dung):
    goods = []
    for line in str(noi_dung or '').split('@'):
        cols = line.split('|')
        if len(cols) < 7:
            continue
        try:
            goods.append({
                'ten': cols[0],
                'model': cols[1],
                'dvt': cols[3],
                'sl': int(str(cols[4]).replace(',', '').strip() or '0'),
                'don_gia': int(str(cols[5]).replace(',', '').strip() or '0'),
                'thue': int(str(cols[6]).replace(',', '').strip() or '0'),
            })
        except Exception:
            continue
    return goods


def fill_item_table(doc, noi_dung):
    goods = parse_goods(noi_dung)
    marker_table = None
    marker_row_idx = -1
    for tb in doc.tables:
        found = False
        for ri, rw in enumerate(tb.rows):
            for c in rw.cells:
                if '{{ITEM_TABLE}}' in (c.text or ''):
                    marker_table = tb
                    marker_row_idx = ri
                    found = True
                    break
            if found:
                break
        if found:
            break

    if marker_table is None or marker_row_idx < 0:
        return len(goods)

    marker_table._tbl.remove(marker_table.rows[marker_row_idx]._tr)
    col_count = len(marker_table.columns)

    for idx, g in enumerate(goods, start=1):
        rw = marker_table.add_row().cells
        thanh_tien = int(g['sl']) * int(g['don_gia'])
        if col_count >= 7:
            rw[0].text = str(idx)
            rw[1].text = str(g['ten'])
            rw[2].text = str(g['model'])
            rw[3].text = str(g['dvt'])
            rw[4].text = str(g['sl'])
            rw[5].text = '{:,}'.format(int(g['don_gia']))
            if col_count == 7:
                rw[6].text = '{:,}'.format(thanh_tien)
            else:
                rw[6].text = str(g['thue'])
                rw[7].text = '{:,}'.format(thanh_tien)
    return len(goods)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--so-bg', type=int, required=True)
    ap.add_argument('--stk', default='')
    ap.add_argument('--bank', default='')
    ap.add_argument('--chuc-vu', default='Giám đốc')
    ap.add_argument('--template', default=r'D:\Fsales_PCCC\mau_hop_dong.docx')
    ap.add_argument('--out-dir', default=r'C:\Users\Admin\Downloads')
    args = ap.parse_args()

    cfg = dict(host='db.fs.rsa.vn', port=3118, user='firesmart', password='123@123a', database='fs_mrb', connection_timeout=8, use_pure=True)
    conn = mysql.connector.connect(**cfg)
    cur = conn.cursor(dictionary=True)

    cur.execute('SELECT lead_id, noi_dung FROM ds_bao_gia WHERE so_bg=%s', (args.so_bg,))
    bg = cur.fetchone()
    if not bg:
        raise SystemExit(f'Không tìm thấy báo giá {args.so_bg}')

    cur.execute('SELECT name, sdt, company, address, mst, email FROM sale_lead WHERE lead_id=%s', (bg['lead_id'],))
    lead = cur.fetchone() or {}

    company = {}
    mst = (lead.get('mst') or '').strip()
    ten_cty = (lead.get('company') or '').strip()
    if mst:
        cur.execute("""
            SELECT ten_cong_ty,mst,dia_chi,email_cong_ty,nguoi_dai_dien,chuc_vu_ndd,stk,ngan_hang,dien_thoai_cong_ty
            FROM ds_cong_ty
            WHERE REPLACE(REPLACE(REPLACE(mst,' ',''),'.',''),'-','')=%s
            ORDER BY ma_kh DESC LIMIT 1
        """, (mst.replace(' ', '').replace('.', '').replace('-', ''),))
        company = cur.fetchone() or {}
    if not company and ten_cty:
        cur.execute("""
            SELECT ten_cong_ty,mst,dia_chi,email_cong_ty,nguoi_dai_dien,chuc_vu_ndd,stk,ngan_hang,dien_thoai_cong_ty
            FROM ds_cong_ty
            WHERE ten_cong_ty=%s
            ORDER BY ma_kh DESC LIMIT 1
        """, (ten_cty,))
        company = cur.fetchone() or {}

    cur.close(); conn.close()

    so_hd = f"{args.so_bg}/HĐKT"
    ngay_ky = datetime.now().strftime('%d/%m/%Y')

    goods_for_total = parse_goods(bg.get('noi_dung') or '')
    tong_hang = 0
    tong_vat = 0
    for g in goods_for_total:
        line_amount = int(g['sl']) * int(g['don_gia'])
        tong_hang += line_amount
        thue = int(g.get('thue') or 0)
        if thue == 8:
            tong_vat += round(line_amount * 0.08)
        elif thue == 10:
            tong_vat += round(line_amount * 0.10)
    tong_cong = tong_hang + tong_vat

    rep_raw = (company.get('nguoi_dai_dien') or '').strip()
    rep_name = rep_raw or (lead.get('name') or '').strip()
    rep_title = (company.get('chuc_vu_ndd') or '').strip()
    if rep_raw and not rep_title and ' - ' in rep_raw:
        left, right = rep_raw.split(' - ', 1)
        if left.strip():
            rep_name = left.strip()
        if right.strip():
            rep_title = right.strip()
    rep_title = rep_title or args.chuc_vu

    company_name = (company.get('ten_cong_ty') or '').strip() or (lead.get('company') or '').strip()
    company_mst = (company.get('mst') or '').strip() or (lead.get('mst') or '').strip()
    company_address = (company.get('dia_chi') or '').strip() or (lead.get('address') or '').strip()
    company_email = (company.get('email_cong_ty') or '').strip() or (lead.get('email') or '').strip()
    company_stk = (company.get('stk') or '').strip() or args.stk
    company_bank = (company.get('ngan_hang') or '').strip() or args.bank
    contact_phone = (lead.get('sdt') or '').strip()

    values = {
        '{so_hd}': so_hd,
        '{contract-date}': ngay_ky,
        '{company_name}': company_name,
        '{address}': company_address,
        '{email_cty}': company_email,
        '{stk}': company_stk,
        '{bank}': company_bank,
        '{mst}': company_mst,
        '{dai_dien}': rep_name,
        '{chuc_vu}': rep_title,
        '{tien-bang-so}': '{:,}'.format(tong_cong),
        '{tien-bang-chu}': to_vn_words(tong_cong),
        '{tong_tien_hang}': '{:,}'.format(tong_hang),
        '{tong_vat}': '{:,}'.format(tong_vat),
        '{tong_cong}': '{:,}'.format(tong_cong),
        '{SO_BG}': str(args.so_bg),
        '{NGAY}': ngay_ky,
        '{TEN_CONG_TY}': company_name,
        '{MST}': company_mst,
        '{DIA_CHI}': company_address,
        '{NGUOI_DAI_DIEN}': rep_name,
        '{CHUC_VU}': rep_title,
        '{SDT}': contact_phone,
        '{TEN_LIEN_HE}': lead.get('name') or '',
        '{SDT_LIEN_HE}': contact_phone,
    }

    template = Path(args.template)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    safe_company = re.sub(r'[^\w\- ]+', '', (company_name or 'KhachHang')).strip().replace(' ', '_')
    out_path = out_dir / f'Hop_dong_BG_{args.so_bg}_{safe_company}.docx'

    doc = Document(str(template))
    replace_all(doc, values)
    item_count = fill_item_table(doc, bg.get('noi_dung') or '')
    doc.save(str(out_path))

    print(str(out_path))
    print(f'items={item_count}; tong_hang={tong_hang:,}; vat={tong_vat:,}; tong_cong={tong_cong:,}')


if __name__ == '__main__':
    main()
