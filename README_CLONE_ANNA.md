# Clone Anna bundle

Nội dung gồm:
- .openclaw/openclaw.json (config runtime)
- .openclaw/workspace/* (persona + memory + rules + skills custom)
- fsales_connector/* (script connector đang dùng)

Khôi phục nhanh trên VPS:
1) Dừng openclaw
2) Copy .openclaw/openclaw.json vào ~/.openclaw/openclaw.json (hoặc đường dẫn tương ứng)
3) Copy .openclaw/workspace vào ~/.openclaw/workspace
4) Copy fsales_connector vào workspace và chạy theo run_api.ps1/uvicorn tương ứng môi trường VPS
5) Khởi động lại openclaw
