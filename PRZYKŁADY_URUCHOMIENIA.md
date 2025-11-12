# Przykłady uruchomienia generatora dokumentacji

## Podstawowe uruchomienie

### Windows (CMD)
```cmd
cd "E:\Dane\Nauka\REVIT\Revit_API\ex_API_R_02\ex_API_R_02_Scripts"
python generate_docs.py
```

### Windows (PowerShell)
```powershell
cd "E:\Dane\Nauka\REVIT\Revit_API\ex_API_R_02\ex_API_R_02_Scripts"
.\generate_docs.ps1
```

### Batch File (podwójne kliknięcie)
```
Kliknij dwukrotnie: GENERUJ_DOKUMENTACJE.bat
```

## Sprawdzenie wersji Python

```bash
python --version
# lub
python3 --version
```

## Testowanie na jednym pliku

Możesz zmodyfikować `generate_docs.py` aby przetestować tylko jeden skrypt:

```python
# W funkcji main(), zmień:
generator.generate_all(scripts_config)

# Na:
generator.generate_all([scripts_config[0]])  # Tylko pierwszy skrypt
```

## Przeglądanie wyników

### Otwórz katalog w eksplorerze
```cmd
explorer DOCS
```

### Otwórz w VS Code
```bash
code DOCS/
```

### Lista wszystkich wygenerowanych plików
```bash
dir DOCS\*.md
# lub w PowerShell:
Get-ChildItem DOCS\*.md
```

## Sprawdzenie zawartości przykładowego pliku

```bash
type "DOCS\06_Make_Lines_.md"
# lub w PowerShell:
Get-Content "DOCS\06_Make_Lines_.md"
```

## Wyszukiwanie w dokumentacji

### Znajdź wszystkie pliki zawierające "Transaction"
```bash
findstr /S /I "Transaction" DOCS\*.md
# lub w PowerShell:
Get-ChildItem DOCS\*.md | Select-String "Transaction"
```

### Znajdź pliki z kategorii "Geometria"
```bash
findstr /S /I "Kategoria: Geometria" DOCS\*.md
```

## Kopiowanie dokumentacji

### Kopia zapasowa
```cmd
xcopy DOCS DOCS_BACKUP /E /I /Y
```

### Przeniesienie do innej lokalizacji
```cmd
xcopy DOCS "C:\Projekty\RevitAPI\Docs" /E /I /Y
```

## Czyszczenie i regeneracja

### Usuń starą dokumentację
```cmd
rmdir /S /Q DOCS
```

### Wygeneruj na nowo
```cmd
python generate_docs.py
```

## Eksport do jednego pliku

### PowerShell - połącz wszystkie pliki
```powershell
Get-Content DOCS\*.md | Out-File "DOCS\ALL_DOCUMENTATION.md" -Encoding UTF8
```

### CMD - połącz wszystkie pliki
```cmd
copy /B DOCS\*.md DOCS\ALL_DOCUMENTATION.md
```

## Konwersja do HTML (wymaga pandoc)

```bash
# Zainstaluj pandoc: https://pandoc.org/installing.html
# Następnie:

pandoc DOCS\06_Make_Lines_.md -o DOCS\06_Make_Lines_.html
```

## Konwersja do PDF (wymaga pandoc i LaTeX)

```bash
pandoc DOCS\06_Make_Lines_.md -o DOCS\06_Make_Lines_.pdf
```

## Statystyki dokumentacji

### Policz pliki
```cmd
dir DOCS\*.md | find /C ".md"
```

### Suma linii kodu we wszystkich plikach
```powershell
(Get-Content DOCS\*.md | Measure-Object -Line).Lines
```

### Rozmiar całej dokumentacji
```powershell
(Get-ChildItem DOCS\*.md | Measure-Object -Property Length -Sum).Sum / 1KB
```

## Automatyzacja z Task Scheduler (Windows)

Utwórz zadanie w Task Scheduler do automatycznego generowania dokumentacji:

```cmd
schtasks /create /tn "GenerujDokumentacjeRevit" /tr "python E:\Dane\Nauka\REVIT\Revit_API\ex_API_R_02\ex_API_R_02_Scripts\generate_docs.py" /sc daily /st 08:00
```

## Integracja z Git

### Inicjalizacja repozytorium
```bash
git init
git add DOCS/
git commit -m "Dodaj wygenerowaną dokumentację Revit API"
```

### Aktualizacja dokumentacji
```bash
python generate_docs.py
git add DOCS/
git commit -m "Aktualizuj dokumentację $(date +%Y-%m-%d)"
git push
```

## GitHub Actions - automatyczna generacja

Utwórz plik `.github/workflows/generate-docs.yml`:

```yaml
name: Generate Documentation

on:
  push:
    paths:
      - '**.cs'
      - '**+*'

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.x'
      - name: Generate docs
        run: python generate_docs.py
      - name: Commit changes
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add DOCS/
          git commit -m "Auto-update documentation" || echo "No changes"
          git push
```

## Docker (opcjonalnie)

### Dockerfile
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
CMD ["python", "generate_docs.py"]
```

### Build i uruchom
```bash
docker build -t revit-docs-generator .
docker run -v $(pwd)/DOCS:/app/DOCS revit-docs-generator
```

## Przykładowe komendy diagnostyczne

### Sprawdź czy wszystkie pliki źródłowe istnieją
```powershell
$files = @(
    "Make+Lines+",
    "Analytical+Model+To+Model+Curves",
    "Topo+Create+Edit"
    # ... dodaj pozostałe
)

foreach ($file in $files) {
    if (Test-Path $file) {
        Write-Host "[OK] $file" -ForegroundColor Green
    } else {
        Write-Host "[BRAK] $file" -ForegroundColor Red
    }
}
```

### Sprawdź rozmiary wygenerowanych plików
```bash
ls -lh DOCS/*.md | awk '{print $5, $9}'
```

## Filtrowanie i przeszukiwanie

### Znajdź wszystkie przykłady użycia Transaction
```bash
grep -r "Transaction" DOCS/ -A 5 -B 2
```

### Wyciągnij wszystkie case studies
```bash
grep -r "Przypadki użycia" DOCS/ -A 10
```

### Lista wszystkich klas Revit API
```bash
grep -r "### Klasy Revit API" DOCS/ -A 20 | grep "^- "
```

## Performance Testing

### Zmierz czas generowania
```bash
# Linux/Mac
time python generate_docs.py

# PowerShell
Measure-Command { python generate_docs.py }
```

## Wskazówki zaawansowane

### Równoległe generowanie (wymaga modyfikacji skryptu)
```python
from multiprocessing import Pool

with Pool(processes=4) as pool:
    results = pool.map(generate_markdown, scripts_config)
```

### Dodaj progress bar (wymaga tqdm)
```python
from tqdm import tqdm

for config in tqdm(scripts_config, desc="Generowanie"):
    generate_markdown(config)
```

---

**Ostatnia aktualizacja:** 2025-11-12
