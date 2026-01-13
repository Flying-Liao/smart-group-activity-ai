# 智慧團康AI - 好樂球互動系統

這是一個結合好樂球握力感測器和AI的團康活動生成系統。

## 專案架構

- **前端 (React + Vite + Tailwind CSS)**: 位於 `smart-group-activity-ai` 目錄，負責用戶界面、Web Bluetooth 通訊和數據可視化。
- **後端 (Flask)**: 位於 `smart-group-activity-backend` 目錄，提供 AI 活動生成 API 服務。

## 部署指南 (Render)

本專案已配置為使用 Render 進行部署。

### 步驟 1: 上傳至 GitHub

請將整個 `smart-group-activity-backend` 目錄的內容上傳到您的 GitHub 倉庫。

### 步驟 2: Render 部署

1. **登入 Render**：登入您的 Render 帳戶。
2. **新建 Web Service**：點擊 "New" -> "Web Service"。
3. **連接 GitHub**：選擇您剛才上傳的 GitHub 倉庫。
4. **配置服務**：
   - **Name**: smart-group-activity-ai (建議)
   - **Root Directory**: (留空，或指向專案根目錄)
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn src.main:app`
   - **Instance Type**: Free (建議測試使用)
5. **部署**：點擊 "Create Web Service"。

Render 將會自動執行部署流程。部署完成後，您將獲得一個公開的 URL，即可在瀏覽器中訪問您的 SaaS 應用。

## 核心功能

- **多設備 BLE 連接**: 支援同時連接多個好樂球設備。
- **實時握力數據監控**: 左右手握力數據實時採集與可視化。
- **AI 團康活動生成**: 根據連接設備的平均握力、人數等數據，智能推薦個性化的團康活動。

## 注意事項

- **Web Bluetooth**: 由於 Web Bluetooth API 的限制，您必須使用支援該功能的瀏覽器 (如 Chrome, Edge, Opera) 且在安全上下文 (HTTPS 或 localhost) 中訪問。Render 部署後會提供 HTTPS 連結，因此可以正常使用。
- **模擬模式**: 應用內建模擬模式，即使沒有好樂球設備，也可以進行功能演示和測試。
