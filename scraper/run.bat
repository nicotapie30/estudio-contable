@echo off
setlocal

set "DATA_DIR=%~dp0data"
set "QUERIES=%~dp0queries.txt"
set "RESULTS=%~dp0results.csv"

if not exist "%DATA_DIR%" mkdir "%DATA_DIR%"

docker run -v "%DATA_DIR%:C:\data" -v "%QUERIES%:C:\queries.txt" -v "%RESULTS%:C:\results.csv" gosom/google-maps-scraper -input C:\queries.txt -results C:\results.csv -depth 3 -c 4 -email -lang es

echo.
echo Scraping completado. Resultados en: %RESULTS%
pause