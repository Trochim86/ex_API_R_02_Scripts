# Quick Start Guide - Generator Dokumentacji Revit API

## Szybkie rozpoczęcie pracy

### Metoda 1: Podwójne kliknięcie (najprostsze)
```
📁 Znajdź plik: GENERUJ_DOKUMENTACJE.bat
🖱️ Kliknij podwójnie
⏱️ Poczekaj 5-10 sekund
✅ Gotowe!
```

### Metoda 2: Python (zalecane)
```bash
python generate_docs.py
```

### Metoda 3: PowerShell
```powershell
.\generate_docs.ps1
```

## Co otrzymujesz?

Po uruchomieniu generatora otrzymasz **29 plików dokumentacji** w katalogu `DOCS/`:

```
DOCS/
├── 06_Make_Lines_.md
├── 07_Analytical_Model_To_Model_Curves.md
├── 08_Topo_Create_Edit.md
├── ...
└── 34_Learn_The_Revit_API_Visual_Studio_Files_.md
```

## Struktura każdego pliku dokumentacji

Każdy plik zawiera:

1. ✅ **Metadane** - nazwa pliku, typ, kategoria, numer
2. 📝 **Opis** - co robi skrypt
3. 🔧 **Komponenty** - metody, klasy, funkcje
4. 📚 **Klasy Revit API** - użyte klasy z Revit
5. 🏗️ **Interfejsy** - IExternalCommand, IUpdater, etc.
6. 📦 **Namespaces** - using statements
7. ⚙️ **Parametry** - wejścia i wyjścia
8. 💡 **Przypadki użycia** - gdzie i jak używać
9. 🔬 **Szczegóły implementacji** - jak działa
10. ✨ **Najlepsze praktyki** - dobre praktyki
11. 🔗 **Rozszerzenia** - powiązane narzędzia
12. ⚠️ **Ostrzeżenia** - na co uważać
13. 💻 **Kod źródłowy** - pełny listing kodu

## Przykład wygenerowanej dokumentacji

```markdown
# Make Lines

## Metadata
- **Plik źródłowy:** `Make+Lines+`
- **Typ:** C#
- **Kategoria:** Tworzenie Geometrii
- **Numer:** 06

## Opis
Skrypt do tworzenia linii modelowych w projekcie Revit...

## Główne komponenty i funkcje
### Metody
- `MakeLines()` - metoda do wykonania operacji
- `MakeLine()` - metoda do wykonania operacji

## Użyte klasy i interfejsy
### Klasy Revit API
- `Document`
- `Transaction`
- `XYZ`
- `Line`
...
```

## Jak przeglądać dokumentację?

### 1. Visual Studio Code (zalecane)
```bash
code DOCS/
```

### 2. Dowolny edytor Markdown
- Typora
- Obsidian
- Markdown Monster
- MarkText

### 3. GitHub / GitLab
Pushuj do repozytorium - dokumentacja będzie automatycznie sformatowana

### 4. Przeglądarka
Użyj rozszerzenia do podglądu Markdown:
- Chrome: "Markdown Preview Plus"
- Firefox: "Markdown Viewer"

## Dostosowywanie

### Dodaj nowy skrypt do dokumentacji

Edytuj `generate_docs.py` (linia ~550):

```python
{
    'number': '35',
    'file': 'Twoj+Plik',
    'title': 'Twoja Nazwa',
    'type': 'C#',
    'category': 'Twoja Kategoria'
}
```

Uruchom ponownie generator:
```bash
python generate_docs.py
```

### Zmień język na angielski

W pliku `generate_docs.py` znajdź funkcję `generate_markdown()` i zmień polskie nagłówki na angielskie:

```python
# Było:
md = f"""# {title}

## Metadata

# Zmień na:
md = f"""# {title}

## Metadata
```

## Rozwiązywanie problemów

### ❌ Problem: "Python nie jest rozpoznawany"
✅ **Rozwiązanie:** Użyj pliku `.bat` lub PowerShell

### ❌ Problem: "Brak uprawnień do uruchomienia PowerShell"
✅ **Rozwiązanie:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### ❌ Problem: "Nie znajduje plików źródłowych"
✅ **Rozwiązanie:** Upewnij się, że uruchamiasz skrypt z katalogu ze skryptami

### ❌ Problem: "Znaki diakrytyczne wyświetlają się źle"
✅ **Rozwiązanie:** Otwórz pliki w edytorze z kodowaniem UTF-8

## Lista wszystkich 29 dokumentacji

| Nr | Nazwa | Kategoria |
|----|-------|-----------|
| 06 | Make Lines | Tworzenie Geometrii |
| 07 | Analytical Model To Model Curves | Model Analityczny |
| 08 | Topo Create Edit | Topografia |
| 09 | Element Intersect Element | Geometria i Analiza |
| 10 | NewDesk 2018 | Tworzenie Instancji Rodzin |
| 11 | New Door 2018 | Tworzenie Instancji Rodzin |
| 12 | Family Type Parameter | Zarządzanie Rodzinami |
| 13 | Dynamic Model Update | Updaters |
| 14 | Wall Modification Updater | Updaters i Events |
| 15 | Prevent Save As Local | Worksharing i Events |
| 16 | Ribbon UI | Interfejs Użytkownika |
| 17 | External Command | Podstawy API |
| 18 | External Command Task Dialog | Interfejs Użytkownika |
| 19 | Pulldown Buttons | Interfejs Użytkownika |
| 20 | My New Form | Windows Forms |
| 21 | Run External Command | Wzorce Projektowe |
| 22 | Finding Nearest Level | Zapytania i Wyszukiwanie |
| 23 | Nearest Column | Geometria i Wyszukiwanie |
| 24 | Drafting Views CAD Links | Widoki i Linki |
| 25 | Get Element Workset | Worksharing |
| 26 | Location | Geometria |
| 27 | Reference Intersector | Geometria i Raycasting |
| 28 | Set Project Units | Konfiguracja Projektu |
| 29 | Extensible Storage | Przechowywanie Danych |
| 30 | Warnings Handler | Obsługa Błędów |
| 31 | Delete All Views | Zarządzanie Widokami |
| 32 | Deletion Elements | Usuwanie Elementów |
| 33 | Boost Your BIM Manifest | Konfiguracja Addin |
| 34 | Learn Revit API VS Files | Projekt Visual Studio |

## Następne kroki

1. ✅ Wygeneruj dokumentację (już zrobione!)
2. 📖 Przeglądaj pliki w katalogu `DOCS/`
3. 🎓 Ucz się z przykładów kodu
4. 🔧 Modyfikuj skrypty według potrzeb
5. 📝 Twórz własne rozszerzenia

## Dodatkowe zasoby

### Dokumentacja Revit API
- 🌐 https://www.revitapidocs.com/
- 📚 https://help.autodesk.com/view/RVT/

### Społeczność
- 💬 Forum: https://forums.autodesk.com/t5/revit-api-forum/bd-p/160
- 📝 Blog: https://thebuildingcoder.typepad.com/
- 🎥 YouTube: "Revit API Tutorial"

### Narzędzia deweloperskie
- 🔍 **RevitLookup** - inspekcja elementów
- 🐍 **pyRevit** - framework Python
- 🛠️ **Revit Python Shell** - REPL dla Revit

---

**Potrzebujesz pomocy?** Sprawdź plik `README_GENERATOR.md` dla pełnej dokumentacji.

**Ostatnia aktualizacja:** 2025-11-12
