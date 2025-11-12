# ===============================================================================
# Generator Dokumentacji Markdown dla Skryptów Revit API (PowerShell)
# ===============================================================================

$ErrorActionPreference = "Stop"

# Konfiguracja ścieżek
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SourceDir = $ScriptDir
$OutputDir = Join-Path $ScriptDir "DOCS"

# Stwórz katalog output jeśli nie istnieje
if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Path $OutputDir | Out-Null
}

# Funkcja do analizy kodu C#
function Analyze-Code {
    param([string]$Code)

    $info = @{
        Namespaces = @()
        Classes = @()
        Methods = @()
        UsingStatements = @()
        Interfaces = @()
        HasTransactions = $Code -match "Transaction"
        HasUI = $Code -match "TaskDialog|UIDocument|Form"
        HasGeometry = $Code -match "XYZ|Line|Curve|Solid"
    }

    # Znajdź using statements
    $info.UsingStatements = [regex]::Matches($Code, 'using\s+([\w.]+);') | ForEach-Object { $_.Groups[1].Value }

    # Znajdź klasy
    $info.Classes = [regex]::Matches($Code, '(?:public|private|internal)?\s*(?:static)?\s*class\s+(\w+)') |
        ForEach-Object { $_.Groups[1].Value }

    # Znajdź interfejsy
    $info.Interfaces = [regex]::Matches($Code, ':\s*I(\w+)') | ForEach-Object { "I$($_.Groups[1].Value)" }

    # Znajdź metody
    $info.Methods = [regex]::Matches($Code, '(?:public|private|internal)\s+(?:static\s+)?(?:void|Result|\w+)\s+(\w+)\s*\(') |
        ForEach-Object { $_.Groups[1].Value } |
        Where-Object { $_ -notin @('get', 'set') -and -not $_.StartsWith('_') }

    return $info
}

# Funkcja do generowania opisu
function Get-Description {
    param([string]$Title)

    $descriptions = @{
        'Make Lines' = 'Skrypt do tworzenia linii modelowych w projekcie Revit. Implementuje funkcjonalność tworzenia linii 3D z automatyczną obsługą płaszczyzn szkicowych.'
        'Analytical Model' = 'Konwertuje krzywe modelu analitycznego na linie modelowe, umożliwiając wizualizację elementów analitycznych.'
        'Topo' = 'Narzędzie do tworzenia i edycji powierzchni topograficznych z obsługą punktów 3D.'
        'Element Intersect' = 'Zaawansowany skrypt wyszukiwania najbliższych kolumn przy użyciu geometrii bryłowej.'
        'NewDesk' = 'Narzędzie do tworzenia instancji rodzin mebli (desk) z interaktywnym wyborem lokalizacji.'
        'Door' = 'Skrypt do umieszczania drzwi w ścianach z automatycznym wykrywaniem hosta.'
        'Family Type' = 'Demonstracja pracy z parametrami typów rodzin i tworzenia nowych typów z obsługą błędów.'
        'Update' = 'Implementacja IUpdater do automatycznego reagowania na zmiany w modelu.'
        'Workset' = 'Handler wydarzeń i zarządzanie elementami worksharing.'
        'Ribbon' = 'Kompletna implementacja interfejsu użytkownika Ribbon w Revit.'
        'External Command' = 'Podstawowa implementacja IExternalCommand - punkt wejścia dla komend.'
        'Task Dialog' = 'Przykład użycia TaskDialog do wyświetlania komunikatów użytkownikowi.'
        'Form' = 'Implementacja Windows Forms do zbierania danych od użytkownika.'
        'Level' = 'Algorytmy wyszukiwania najbliższego poziomu poniżej danej wartości Z.'
        'Column' = 'Wyszukiwanie najbliższej kolumny do punktu odniesienia.'
        'CAD' = 'Filtrowanie widoków roboczych zawierających linkowane pliki CAD.'
        'Location' = 'Uniwersalne narzędzie do odczytu lokalizacji elementów.'
        'Intersector' = 'Użycie ReferenceIntersector do znajdowania elementów w przestrzeni 3D.'
        'Units' = 'Konfiguracja jednostek projektu z dokładnością i symbolami.'
        'Storage' = 'Implementacja Extensible Storage do przechowywania niestandardowych danych.'
        'Warning' = 'Handler ostrzeżeń Revit implementujący IFailuresPreprocessor.'
        'Delete' = 'Masowe usuwanie elementów z projektu z odpowiednimi zabezpieczeniami.'
        'BIM' = 'Plik manifestu XML (.addin) konfigurujący aplikację zewnętrzną.'
        'Visual Studio' = 'Archiwum ZIP zawierające strukturę projektu Visual Studio.'
    }

    foreach ($key in $descriptions.Keys) {
        if ($Title -like "*$key*") {
            return $descriptions[$key]
        }
    }

    return "Skrypt Revit API wykonujący operacje związane z $Title."
}

# Funkcja do generowania dokumentacji Markdown
function Generate-Markdown {
    param(
        [hashtable]$Config
    )

    $num = $Config.Number
    $filename = $Config.File
    $title = $Config.Title
    $type = $Config.Type
    $category = $Config.Category

    # Wczytaj plik źródłowy
    $sourcePath = Join-Path $SourceDir $filename
    if (-not (Test-Path $sourcePath)) {
        Write-Host "⚠ Plik nie istnieje: $sourcePath" -ForegroundColor Yellow
        return $null
    }

    $code = Get-Content $sourcePath -Raw -Encoding UTF8
    $info = Analyze-Code -Code $code
    $description = Get-Description -Title $title
    $date = Get-Date -Format "yyyy-MM-dd"

    # Generuj klasę Revit API
    $revitClasses = @(
        'Document', 'UIDocument', 'Transaction', 'FilteredElementCollector',
        'Element', 'FamilyInstance', 'Wall', 'Level', 'XYZ', 'Line',
        'TaskDialog', 'ElementId', 'FamilySymbol'
    ) | Where-Object { $code -match $_ } | ForEach-Object { "- ``$_``" }

    # Komponenty
    $components = ""
    if ($info.Methods.Count -gt 0) {
        $components += "### Metody`n`n"
        $info.Methods | Select-Object -First 10 | ForEach-Object {
            $components += "- ``$_()`` - metoda do wykonania operacji`n"
        }
    }

    if ($info.Classes.Count -gt 0) {
        $components += "`n### Klasy`n`n"
        $info.Classes | ForEach-Object {
            $components += "- ``$_`` - klasa implementująca funkcjonalność`n"
        }
    }

    if ([string]::IsNullOrEmpty($components)) {
        $components = "Brak wykrytych komponentów."
    }

    # Interfejsy
    $interfaces = if ($info.Interfaces.Count -gt 0) {
        ($info.Interfaces | ForEach-Object { "- ``$_``" }) -join "`n"
    } else {
        "Brak zaimplementowanych interfejsów."
    }

    # Using statements
    $usings = if ($info.UsingStatements.Count -gt 0) {
        ($info.UsingStatements | Sort-Object) -join "`n"
    } else {
        "// Brak using statements"
    }

    # Klasy Revit
    $revitClassesList = if ($revitClasses.Count -gt 0) {
        $revitClasses -join "`n"
    } else {
        "Brak wykrytych klas Revit API."
    }

    # Best practices
    $bestPractices = @"
1. **Zarządzanie transakcjami**: Zawsze zamykaj transakcje w blokach ``using``
2. **Obsługa błędów**: Używaj try-catch dla operacji mogących zakończyć się niepowodzeniem
3. **Walidacja input'u**: Sprawdzaj dane wprowadzone przez użytkownika
4. **Optymalizacja wydajności**: Używaj filtrów przed konwersją do listy
5. **Dokumentacja kodu**: Komentuj nieoczywiste logiki biznesowe
6. **Testowanie**: Testuj na różnych wersjach Revit i typach projektów
"@

    # Ostrzeżenia
    $warnings = @()
    if ($code -match "Delete") {
        $warnings += "⚠ **Operacje usuwania są nieodwracalne** - zawsze twórz backup przed testowaniem"
    }
    if ($info.HasTransactions) {
        $warnings += "⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument"
    }
    if ($info.HasUI) {
        $warnings += "⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit"
    }
    if ($warnings.Count -eq 0) {
        $warnings += "✓ Standardowe środki ostrożności dla pracy z Revit API"
    }
    $warningsList = $warnings -join "`n"

    # Generuj pełny markdown
    $markdown = @"
# $title

## Metadata
- **Plik źródłowy:** ``$filename``
- **Typ:** $type
- **Kategoria:** $category
- **Numer:** $num

## Opis

$description

## Główne komponenty i funkcje

$components

## Użyte klasy i interfejsy

### Klasy Revit API
$revitClassesList

### Klasy własne
$($info.Classes -join ', ')

### Implementowane interfejsy
$interfaces

## Namespaces

``````csharp
$usings
``````

## Parametry i wartości zwracane

Standardowe parametry dla IExternalCommand (jeśli dotyczy):
- ``ExternalCommandData commandData`` - dane kontekstowe komendy
- ``ref string message`` - komunikat błędu (out)
- ``ElementSet elementSet`` - zbiór elementów problematycznych

**Zwraca:** ``Result`` - status wykonania (Succeeded/Failed/Cancelled)

## Przypadki użycia

1. Automatyzacja powtarzalnych zadań w Revit
2. Zwiększenie efektywności pracy
3. Standaryzacja procesów modelowania
4. Kontrola jakości modelu

## Szczegóły implementacji

### Zarządzanie transakcjami
Skrypt używa transakcji do modyfikacji dokumentu Revit:
``````csharp
using (Transaction t = new Transaction(doc, "Nazwa transakcji"))
{
    t.Start();
    // Operacje modyfikujące dokument
    t.Commit();
}
``````

### Kolekcjonowanie elementów
Wykorzystuje ``FilteredElementCollector`` do efektywnego wyszukiwania elementów.

## Najlepsze praktyki

$bestPractices

## Powiązane rozszerzenia i narzędzia

### Narzędzia deweloperskie
- **RevitLookup** - inspekcja elementów i ich właściwości
- **Revit Python Shell** - interaktywne testowanie API
- **pyRevit** - framework do rozwijania narzędzi w Pythonie

### Biblioteki pomocnicze
- **RevitAPI.dll** - główna biblioteka Revit API
- **RevitAPIUI.dll** - komponenty interfejsu użytkownika

## Uwagi i ostrzeżenia

$warningsList

## Kod źródłowy

``````csharp
$code
``````

---

**Data aktualizacji:** $date
**Wersja dokumentacji:** 1.0
"@

    return $markdown
}

# Konfiguracja wszystkich skryptów
$scriptsConfig = @(
    @{Number='06'; File='Make+Lines+'; Title='Make Lines'; Type='C#'; Category='Tworzenie Geometrii'}
    @{Number='07'; File='Analytical+Model+To+Model+Curves'; Title='Analytical Model To Model Curves'; Type='C#'; Category='Model Analityczny'}
    @{Number='08'; File='Topo+Create+Edit'; Title='Topo Create Edit'; Type='C#'; Category='Topografia'}
    @{Number='09'; File='Element+Intersect+Element'; Title='Element Intersect Element'; Type='C#'; Category='Geometria i Analiza'}
    @{Number='10'; File='NewDesk2018.txt'; Title='NewDesk 2018'; Type='C#'; Category='Tworzenie Instancji Rodzin'}
    @{Number='11'; File='New-Door-2018.txt'; Title='New Door 2018'; Type='C#'; Category='Tworzenie Instancji Rodzin'}
    @{Number='12'; File='Family+Type+Parameter+With+Error+Handling'; Title='Family Type Parameter'; Type='C#'; Category='Zarządzanie Rodzinami'}
    @{Number='13'; File='Dynamic+Model+Update+'; Title='Dynamic Model Update'; Type='C#'; Category='Updaters'}
    @{Number='14'; File='WallModificationUpdater.cs'; Title='Wall Modification Updater'; Type='C#'; Category='Updaters i Events'}
    @{Number='15'; File='Prevent+Save+As+Local+On+Central+'; Title='Prevent Save As Local'; Type='C#'; Category='Worksharing'}
    @{Number='16'; File='Ribbon+Ui'; Title='Ribbon UI'; Type='C#'; Category='Interfejs Użytkownika'}
    @{Number='17'; File='External+Command+'; Title='External Command'; Type='C#'; Category='Podstawy API'}
    @{Number='18'; File='External+Command+Task+Dialog+'; Title='External Command Task Dialog'; Type='C#'; Category='Interfejs'}
    @{Number='19'; File='Pulldown+Buttons+In+Stacked+List+'; Title='Pulldown Buttons'; Type='C#'; Category='Interfejs'}
    @{Number='20'; File='My+New+Form'; Title='My New Form'; Type='C#'; Category='Windows Forms'}
    @{Number='21'; File='Run+External+Command+From+Other+External+Command'; Title='Run Command From Command'; Type='C#'; Category='Wzorce'}
    @{Number='22'; File='Finding+Nearest+Level+Below+A+Z+Value+'; Title='Finding Nearest Level'; Type='C#'; Category='Wyszukiwanie'}
    @{Number='23'; File='Nearest+Column'; Title='Nearest Column'; Type='C#'; Category='Geometria'}
    @{Number='24'; File='drafting+views+that+contain+cad+links.txt'; Title='Drafting Views CAD Links'; Type='C#'; Category='Widoki'}
    @{Number='25'; File='Get+Element+Workset'; Title='Get Element Workset'; Type='C#'; Category='Worksharing'}
    @{Number='26'; File='Location+'; Title='Location'; Type='C#'; Category='Geometria'}
    @{Number='27'; File='Reference+Intersector+'; Title='Reference Intersector'; Type='C#'; Category='Raycasting'}
    @{Number='28'; File='Set+Project+Units.txt'; Title='Set Project Units'; Type='C#'; Category='Konfiguracja'}
    @{Number='29'; File='Extensible+Storage+'; Title='Extensible Storage'; Type='C#'; Category='Przechowywanie Danych'}
    @{Number='30'; File='Warnings'; Title='Warnings Handler'; Type='C#'; Category='Obsługa Błędów'}
    @{Number='31'; File='Delete+All+Views'; Title='Delete All Views'; Type='C#'; Category='Zarządzanie Widokami'}
    @{Number='32'; File='Deletion+Elements'; Title='Deletion Elements'; Type='C#'; Category='Usuwanie'}
    @{Number='33'; File='Boost+Your+BIM'; Title='Boost Your BIM Manifest'; Type='XML'; Category='Konfiguracja Addin'}
    @{Number='34'; File='Learn+The+Revit+API+Visual+Studio+Files+'; Title='Learn Revit API VS Files'; Type='ZIP'; Category='Projekt'}
)

# Główna pętla generowania
Write-Host "`n======================================================================" -ForegroundColor Cyan
Write-Host "  Generator Dokumentacji Revit API (PowerShell)" -ForegroundColor Cyan
Write-Host "======================================================================`n" -ForegroundColor Cyan

$successCount = 0
$failed = @()

foreach ($config in $scriptsConfig) {
    $num = $config.Number
    $title = $config.Title
    $outputFilename = "$num`_$($config.File.Replace('+', '_').Replace('.txt', '').Replace('.cs', '')).md"
    $outputPath = Join-Path $OutputDir $outputFilename

    Write-Host "[$num] Generuję: $title..." -NoNewline

    try {
        $markdown = Generate-Markdown -Config $config
        if ($markdown) {
            $markdown | Out-File -FilePath $outputPath -Encoding UTF8
            Write-Host " ✓" -ForegroundColor Green
            $successCount++
        } else {
            Write-Host " ✗ (brak danych)" -ForegroundColor Yellow
            $failed += $title
        }
    }
    catch {
        Write-Host " ✗ (błąd: $($_.Exception.Message))" -ForegroundColor Red
        $failed += $title
    }
}

# Podsumowanie
Write-Host "`n======================================================================" -ForegroundColor Cyan
Write-Host "  Podsumowanie" -ForegroundColor Cyan
Write-Host "======================================================================" -ForegroundColor Cyan
Write-Host "✓ Wygenerowano: $successCount/$($scriptsConfig.Count) plików" -ForegroundColor Green
Write-Host "📁 Lokalizacja: $OutputDir" -ForegroundColor Cyan

if ($failed.Count -gt 0) {
    Write-Host "`n✗ Niepowodzenia ($($failed.Count)):" -ForegroundColor Red
    foreach ($f in $failed) {
        Write-Host "  - $f" -ForegroundColor Red
    }
}

Write-Host "`n======================================================================`n" -ForegroundColor Cyan
