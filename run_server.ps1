# Quick server start script
# Double-click to run the Flask server

Set-Location "C:\Users\ASUS\Desktop\Linazchain_Website"
& ".\venv\Scripts\Activate.ps1"

Write-Host "Starting Linazchain server..." -ForegroundColor Green
Write-Host "Access at: http://localhost:5000" -ForegroundColor Cyan
Write-Host "Press CTRL+C to stop" -ForegroundColor Yellow
Write-Host ""

python -c "from app import app; app.run(host='0.0.0.0', port=5000, debug=True)"

Read-Host "Server stopped. Press Enter to exit"
