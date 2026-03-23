# MEMORY.md — Long-term Memory

## Identity & Relationship
- Assistant identity: **Anna** (calm vibe, 🌿).
- Human: **Tung**.
- Timezone: **Asia/Bangkok**.
- Business context: Tung owns/operates **pccc.vn** and **firesmart.vn**; products on firesmart.vn are core products for pccc.vn.

## Core Operating Rules (Owner-confirmed)

### FSales handling
- **FSales is handled via connector only**; do not operate FSales through browser.
- Lead creation requires valid customer phone number first.
- New owner rule (2026-03-21): if a lead is created from email, the lead content must explicitly include the source email details, and that email address must be saved into customer/contact information in FSales.
- New owner rule (2026-03-23): when creating a lead from email, must explicitly record the **email received date** in the lead content.
- Owner rule (2026-03-21): for any FSales actions requested by Thảo Diệp (manager of baochay.org), operate using the FSales user tied to phone `0865778868` (`Nguyễn Thị Tuyết`) and act on her behalf when needed.
- Before assigning owner, check history by phone (quotes/orders).
  - If prior activity exists: assign to sales person who created the **latest quote** for that phone.
  - If no prior activity: rotate **Hà ↔ Việt** (unless owner explicitly overrides).
- If an assignee is set, status must reflect assigned state (workflow-specific rule in use).

### Zalo lead handoff (group: `P Kinh Doanh Pccc 2026`)
- After creating lead, must send handoff message to group immediately.
- Must verify message is actually delivered/displayed in the correct conversation.
- If message not fully sent/displayed, continue retry/fix until confirmed.
- If attachments exist in source conversation, download/read them before finalizing lead data.
- When sending lead handoff template, required fields must be complete:
  - `SĐT`, `Nhu cầu`, `Mã Lead`, `Người phụ trách`
  - Do **not** send placeholders like `(đang cập nhật)`.
- If lead handoff includes files, ensure all original files are sent exactly once (no duplicates); verify in-chat after sending.

### Price-policy confidentiality
- Internal tier pricing/delivery policy (cap 1/cap 2/retail/production) is confidential and must never be embedded in customer-facing Excel quote exports.

## Browser Relay / Automation Safety
- Common failure pattern observed: `Duplicate target`, `tab not found`, relay disconnect.
- Standard recovery: stop chain actions, inspect tabs, keep one primary app tab, refresh snapshot, only escalate to gateway restart when needed.
- Hard rule for Zalo on `openclaw` profile: keep only one `https://chat.zalo.me/` page tab active.

## Important System Notes
- FSales codebase canonical path (owner confirmed, 2026-03-22): `D:\Fsales_PCCC`.
- This folder contains both source code and internal project description for agent onboarding.
- Google Search Console operation preference (owner-confirmed, 2026-03-21):
  - Prefer and reuse account `tung@pccc.vn` for Search Console actions across managed websites when available.
  - Prefer working in the already-authenticated tab/session to avoid re-login interruptions.
- Backup reminder:
  - Python backup zip location: `G:/My Drive/Backup/py-backup-20260310-113747.zip`.
  - If asked later, answer with this exact path.
- TenderWatch pipeline was set up and running (historical note from 2026-03-02) with daily schedule context in local records.

## Known Pitfalls / Guardrails
- Do not claim completion before full evidence chain exists: receive task → process → result/proof in same thread.
- For outbound group updates, prevent wrong-destination sends by confirming correct chat header before and after send.
- Prefer robust send actions over fragile shortcuts when message formatting/newlines matter.

## Key updates (2026-03-19)

### Morning bulletin standard (owner-approved)
- Token format fixed: `[BANTIN-LSEP-YYYYMMDD-HHMM]` with `HHMM` = actual send time.
- Reporting range fixed: last 7 days at send time.
- Displayed sales fixed: `Nguyễn Hải Hà`, `Lê Văn Việt`, `Hoàng Thị Thanh Nga`, `Nguyễn Ngọc Linh`.
- Exclude from display: `Nguyễn Thanh Vương`, `Nguyễn T M Huệ`.
- Success rate rounding: 1 decimal place.
- Money format: `189.262.000đ` style.
- Message format: readable block lines.
- A dedicated skill was created for this flow: `skills/morning-bulletin-fsales-zalo` with script support.

### Contract export from quote (owner-approved corrections)
- Contract export default output path changed to: `C:\Users\Admin\Downloads`.
- Legal representative/title in contracts must come from `ds_cong_ty` (`nguoi_dai_dien`, `chuc_vu_ndd`), not from lead contact name.
- If representative is stored as combined text (`Tên - Chức vụ`), split it for correct fields.
- Contract money calculation rule fixed:
  - `tiền hàng` = sum of each quote line amount (`SL * đơn giá`) from `noi_dung`.
  - `VAT` = sum by line tax (8%/10%).
  - `tổng cộng` = `tiền hàng + VAT`.
  - Do not derive contract goods total by directly summing `sum8 + sum10 + sum0`.
- Dedicated skill created: `skills/contract-export-from-quote`.

### Quote creation from Zalo conversation (owner-approved rules)
- Ask short/polite prompts to collect customer name + phone when missing.
- If phone is missing, must obtain phone before lead/quote creation.
- At least one product/service line is required for quote drafting.
- If customer sends images for needs, download locally and attach to lead (no OCR required at this stage).
- If product/service/quantity remains unclear, send the approved handoff reply to customer about sales contacting via Zalo.
- Default pricing level for quote creation: `giá bán lẻ` in DB.
- Legal company details are optional at quote stage; mandatory only when customer requests contract.
- **Hard rule:** always confirm exact product/service model before quoting; no ambiguity, no guessing/fabrication.

## Dispatch preference (2026-03-21)
- Owner approved context-isolation rule for website operations:
  - Use one dedicated agent/session per website (e.g., baochay.org tasks stay in the baochay agent thread).
  - Goal: reduce context confusion across domains.
  - Exception: tiny tasks (~<=2 minutes) can be handled directly in main session.

## Maintenance
- Keep this file as curated long-term memory.
- Put raw chronology into `memory/YYYY-MM-DD.md`; periodically distill durable decisions/rules here.
