# Generator Dokumentacji Revit API

Automatyczny generator dokumentacji Markdown dla skryptów Revit API w języku C#.

## Opis

Narzędzie analizuje kod źródłowy skryptów Revit API i automatycznie generuje pełną dokumentację w formacie Markdown, zawierającą:

- Metadane (nazwa pliku, typ, kategoria, numer)
- Szczegółowy opis funkcjonalności
- Główne komponenty i funkcje
- Użyte klasy Revit API
- Interfejsy i namespaces
- Parametry i wartości zwracane
- Przypadki użycia
- Szczegóły implementacji
- Najlepsze praktyki
- Uwagi i ostrzeżenia
- Pełny kod źródłowy

## Dostępne wersje

### 1. Python (`generate_docs.py`)
**Zalecany dla:** Użytkowników z zainstalowanym Pythonem

**Wymagania:**
- Python 3.7 lub nowszy
- Żadne dodatkowe biblioteki (używa tylko standardowej biblioteki)

**Uruchomienie:**
```bash
python generate_docs.py
```

lub

```bash
python3 generate_docs.py
```

### 2. PowerShell (`generate_docs.ps1`)
**Zalecany dla:** Użytkowników Windows bez Pythona

**Wymagania:**
- PowerShell 5.1 lub nowszy (wbudowany w Windows 10/11)

**Uruchomienie:**
```powershell
.\generate_docs.ps1
```

Lub z PowerShell ISE:
```powershell
& "E:\Dane\Nauka\REVIT\Revit_API\ex_API_R_02\ex_API_R_02_Scripts\generate_docs.ps1"
```

## Struktura plików

```
ex_API_R_02_Scripts/
│
├── generate_docs.py          # Generator Python
├── generate_docs.ps1          # Generator PowerShell
├── README_GENERATOR.md        # Ten plik
│
├── Make+Lines+                # Pliki źródłowe skryptów
├── Analytical+Model+...
├── Topo+Create+Edit
├── ...
│
└── DOCS/                      # Wygenerowana dokumentacja
    ├── 06_Make_Lines_.md
    ├── 07_Analytical_Model_To_Model_Curves.md
    ├── 08_Topo_Create_Edit.md
    ├── ...
    └── 34_Learn_The_Revit_API_Visual_Studio_Files_.md
```

## Wygenerowane pliki dokumentacji

Generator automatycznie tworzy 29 plików markdown dla następujących skryptów:

| Nr | Plik | Kategoria |
|----|------|-----------|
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
| 19 | Pulldown Buttons In Stacked List | Interfejs Użytkownika |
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

## Funkcje analizy kodu

Generator automatycznie wykrywa i dokumentuje:

### 1. Struktury kodu
- Klasy (własne i Revit API)
- Metody publiczne i prywatne
- Interfejsy (IExternalCommand, IUpdater, itp.)
- Namespaces i using statements

### 2. Funkcjonalności
- Użycie transakcji
- Elementy UI (TaskDialog, Forms)
- Operacje geometryczne (XYZ, Line, Solid)
- Kolekcje i filtry (FilteredElementCollector)

### 3. Wzorce i praktyki
- Zarządzanie zasobami (using statements)
- Obsługa błędów (try-catch)
- Updater'y i события
- Worksharing

## Dostosowywanie generatora

### Dodawanie nowych skryptów

W pliku `generate_docs.py` (linia ~550) lub `generate_docs.ps1` (linia ~150), dodaj nowy wpis do listy `scripts_config`:

```python
{
    'number': '35',
    'file': 'Nazwa+Pliku',
    'title': 'Nazwa Skryptu',
    'type': 'C#',
    'category': 'Kategoria'
}
```

### Modyfikacja opisów

Opisy skryptów można dostosować w funkcji `_generate_description()` (Python) lub `Get-Description` (PowerShell).

### Zmiana struktury dokumentacji

Struktura markdown jest definiowana w metodzie `generate_markdown()`. Możesz dodać nowe sekcje lub zmienić kolejność istniejących.

## Przykład użycia

### Krok 1: Uruchom generator

```bash
python generate_docs.py
```

### Krok 2: Sprawdź wyniki

```
======================================================================
  Generator Dokumentacji Revit API
======================================================================

[06] Generuję: Make Lines... OK
[07] Generuję: Analytical Model To Model Curves... OK
...
[34] Generuję: Learn The Revit API Visual Studio Files... OK

======================================================================
  Podsumowanie
======================================================================
[OK] Wygenerowano: 29/29 plikow
[INFO] Lokalizacja: E:\...\DOCS

======================================================================
```

### Krok 3: Przeglądaj dokumentację

Otwórz katalog `DOCS/` i przeglądaj pliki `.md` w dowolnym edytorze Markdown (Visual Studio Code, Typora, Obsidian, GitHub, itp.)

## Rozwiązywanie problemów

### Problem: "UnicodeEncodeError" w Pythonie
**Rozwiązanie:** Skrypt został zaktualizowany aby używać prostych znaków ASCII zamiast Unicode.

### Problem: PowerShell nie pozwala na uruchomienie skryptu
**Rozwiązanie:** Zmień politykę wykonywania:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: Brak pliku źródłowego
**Rozwiązanie:** Sprawdź czy nazwa pliku w konfiguracji dokładnie odpowiada nazwie pliku na dysku (wielkość liter, znaki specjalne).

### Problem: Pusta dokumentacja
**Rozwiązanie:** Upewnij się, że plik źródłowy zawiera kod w C# (nie jest pusty lub uszkodzony).

## Rozszerzenia i ulepszenia

Możliwe przyszłe rozszerzenia:

1. **Export do HTML/PDF** - konwersja markdown na inne formaty
2. **Analiza zależności** - wykrywanie powiązań między skryptami
3. **Generowanie diagramów** - UML, flow charts
4. **Weryfikacja przykładów** - sprawdzanie kompilacji kodu
5. **Tłumaczenie** - wielojęzyczna dokumentacja
6. **Integracja z Git** - automatyczne generowanie przy commit'ach
7. **Index Generator** - automatyczne tworzenie spisu treści
8. **Search Integration** - dodanie wyszukiwarki full-text

## Licencja i autorzy

Generator stworzony do celów edukacyjnych dla projektów Revit API.

**Autor dokumentacji:** Claude Code (Anthropic)
**Data utworzenia:** 2025-11-12

## Kontakt i wsparcie

Pytania, problemy lub sugestie? Sprawdź:
- Dokumentację Revit API: https://www.revitapidocs.com/
- Forum Revit API: https://forums.autodesk.com/t5/revit-api-forum/bd-p/160
- Building Coder Blog: https://thebuildingcoder.typepad.com/

---

**Ostatnia aktualizacja:** 2025-11-12
**Wersja generatora:** 1.0
