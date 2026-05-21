$ErrorActionPreference = "Stop"
$scraperDir = "C:\Users\Nico\Desktop\Programacion\Proyectos\estudio-contable\scraper"

docker run -v "$scraperDir\data:/data" -v "$scraperDir\queries.txt:/queries.txt" -v "$scraperDir\output:/output" gosom/google-maps-scraper -input /queries.txt -results /output/leads.csv -depth 10 -c 6 -email -lang es -exit-on-inactivity 10m