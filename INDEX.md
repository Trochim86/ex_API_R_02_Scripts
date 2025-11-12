# ex_API_R_02_Scripts - Dokumentacja Skryptów

Kompletna kolekcja skryptów i przykładów Revit API demonstrujących różne funkcjonalności i techniki programowania.

**Liczba skryptów:** 37
**Wersja:** ex_API_R_02
**Opis:** Przykłady obejmują zarządzanie zaznaczeniami, tworzenie geometrii, obsługę zdarzeń, interfejs użytkownika i wiele innych.

---

## Spis Treści

1. [Skrypty do Zarządzania Zaznaczeniami](#zarządzanie-zaznaczeniami)
2. [Skrypty do Tworzenia i Edycji Geometrii](#tworzenie-i-edycja-geometrii)
3. [Skrypty do Tworzenia Rodzin i Instancji](#tworzenie-rodzin-i-instancji)
4. [Skrypty Obsługi Zdarzeń](#obsługa-zdarzeń-i-aktualizacji)
5. [Skrypty Interfejsu Użytkownika](#interfejs-użytkownika--ui)
6. [Skrypty Queries i Filtrowania](#queries-i-filtrowanie)
7. [Skrypty Utility i Konfiguracji](#utility-i-konfiguracja)

---

## Zarządzanie Zaznaczeniami

### [2016 Selection Source Code](./DOCS/01_Selection_Source_Code.md)
**Plik:** `2016+Selection+Source+Code`
**Typ:** Kod C#
Zarządzanie zaznaczeniami elementów w Revit.
- `SetSelectedElements()` - zaznacza wszystkie ściany
- `SelectedElements()` - wyświetla listę zaznaczonych elementów
- **Kategorie:** UIDocument, FilteredElementCollector, TaskDialog

### [Select Element](./DOCS/02_Select_Element.md)
**Plik:** `Select+Element`
**Typ:** Kod C#
Podstawowa funkcjonalność wybierania elementu i wyświetlania informacji.
- Wyświetla: nazwę, ID, opcję projektową
- **Kategorie:** PickObject, Element Properties

### [Select Edge Face](./DOCS/03_Select_Edge_Face.md)
**Plik:** `Select+Edge+Face+`
**Typ:** Kod C#
Wybieranie krawędzi i ścian z geometrii elementów.
- `selectFace()` - wybór ścian z obliczaniem powierzchni
- `selectEdge()` - wybór krawędzi z obliczaniem długości
- **Kategorie:** Face, Edge, Geometry

### [Selection Filter](./DOCS/04_Selection_Filter.md)
**Plik:** `Selection+Filter+`
**Typ:** Kod C#
Filtrowanie wyboru do określonych kategorii.
- `GenericSelectionFilter` - implementacja ISelectionFilter
- Filtruje ściany i podłogi
- **Kategorie:** ISelectionFilter, Category Filter

### [Selection Exception](./DOCS/05_Selection_Exception.md)
**Plik:** `Selection+Exception+`
**Typ:** Kod C#
Obsługa wyjątków przy wyborze elementu.
- Obsługa `OperationCanceledException`
- Best practices dla try-catch
- **Kategorie:** Error Handling, Exception Management

---

## Tworzenie i Edycja Geometrii

### [Make Lines](./DOCS/06_Make_Lines.md)
**Plik:** `Make+Lines+`
**Typ:** Kod C#
Tworzenie linii modelu z obsługą złożonej geometrii.
- Obsługa geometrii liniowej i krzywej
- Obliczanie normalnych do płaszczyzny
- **Kategorie:** ModelLine, SketchPlane, Geometry Validation

### [Analytical Model To Model Curves](./DOCS/07_Analytical_Model_Curves.md)
**Plik:** `Analytical+Model+To+Model+Curves`
**Typ:** Kod C#
Konwersja modeli analitycznych na krzywe.
- `AnalyticalModelToLines()` - konwersja krzywych
- Automatyczne tworzenie linii modelu
- **Kategorie:** Analytical Model, Geometry Conversion

### [Topo Create Edit](./DOCS/08_Topo_Create_Edit.md)
**Plik:** `Topo+Create+Edit`
**Typ:** Kod C#
Tworzenie i edycja powierzchni topograficznych.
- `CreateTopo()` - tworzenie nowej powierzchni
- `EditTopo()` - edycja istniejącej
- **Kategorie:** Topography, TopographyEditScope

### [Element Intersect Element](./DOCS/09_Element_Intersect_Element.md)
**Plik:** `Element+Intersect+Element`
**Typ:** Kod C#
Wyszukiwanie elementów przecinających się z geometrią.
- Analiza wizualna geometrii (AVF)
- Filtrowanie przez elementy geometryczne
- **Kategories:** Geometry Analysis, AVF

---

## Tworzenie Rodzin i Instancji

### [NewDesk 2018](./DOCS/10_NewDesk2018.md)
**Plik:** `NewDesk2018.txt`
**Typ:** Kod C#
Tworzenie instancji meblowych (biurka).
- Wyszukiwanie rodziny po nazwie
- Tworzenie instancji z wyborem punktu
- **Kategorie:** Family Instance, Point Selection

### [New Door 2018](./DOCS/11_New_Door_2018.md)
**Plik:** `New-Door-2018.txt`
**Typ:** Kod C#
Tworzenie drzwi w ścianach.
- Wyszukiwanie rodziny drzwi
- Orientacja względem ścian
- **Kategorie:** Door Family, Wall Insertion

### [Family Type Parameter With Error Handling](./DOCS/12_Family_Type_Parameter.md)
**Plik:** `Family+Type+Parameter+With+Error+Handling`
**Typ:** Kod C#
Tworzenie parametrów i typów rodziny.
- Sprawdzanie istniejących parametrów
- Obsługa błędów FirstOrDefault
- **Kategorie:** Family Types, Parameters

---

## Obsługa Zdarzeń i Aktualizacji

### [Dynamic Model Update](./DOCS/13_Dynamic_Model_Update.md)
**Plik:** `Dynamic+Model+Update+`
**Typ:** Kod C#
Implementacja dynamicznego aktualizera modelu.
- `TextTypeUpdater` - implementacja IUpdater
- Monitorowanie dodawania nowych typów
- **Kategorie:** IUpdater, UpdaterRegistry, Events

### [Wall Modification Updater](./DOCS/14_WallModificationUpdater.md)
**Plik:** `WallModificationUpdater.cs`
**Typ:** Kod C#
Aktualizacja ścian i tworzenie części (Parts).
- `IUpdater` do monitoracji zmian ścian
- Automatyczne tworzenie części
- **Kategorie:** Parts, Wall Modification, Threading

### [Prevent Save As Local On Central](./DOCS/15_Prevent_Save_As_Local.md)
**Plik:** `Prevent+Save+As+Local+On+Central+`
**Typ:** Kod C#
Zapobieganie błędom w projektach współpracujących.
- Rejestracja zdarzeń `DocumentSavingAs`
- Ochrona pliku centralnego
- **Kategorie:** Worksharing, Events, Validation

---

## Interfejs Użytkownika (UI)

### [Ribbon UI](./DOCS/16_Ribbon_UI.md)
**Plik:** `Ribbon+Ui`
**Typ:** Kod C#
Kompleksowa implementacja wstążki Revit.
- Tworzenie wstążki z panelami
- Przyciski zwykłe, rozwijalne i ułożone w stosy
- **Kategorie:** RibbonPanel, PushButton, PulldownButton

### [External Command](./DOCS/17_External_Command.md)
**Plik:** `External+Command+`
**Typ:** Kod C#
Implementacja podstawowej komendy zewnętrznej.
- Integracja z formularzem niestandardowym
- Przesunięcie elementów (MoveElement)
- **Kategorie:** IExternalCommand, Form Integration

### [External Command Task Dialog](./DOCS/18_External_Command_Task_Dialog.md)
**Plik:** `External+Command+Task+Dialog+`
**Typ:** Kod C#
Najprostsza komenda z dialogiem.
- `IExternalCommand` implementacja
- `TaskDialog` - okno dialogowe
- **Kategorie:** Dialog, User Feedback

### [Pulldown Buttons In Stacked List](./DOCS/19_Pulldown_Buttons_Stacked.md)
**Plik:** `Pulldown+Buttons+In+Stacked+List+`
**Typ:** Kod C#
Tworzenie zaawansowanego układu przycisków.
- Przyciski rozwijalne w stosy
- Wielopoziomowe menu
- **Kategorie:** RibbonPanel, Menu Layout

### [My New Form](./DOCS/20_My_New_Form.md)
**Plik:** `My+New+Form`
**Typ:** Kod C#
Niestandardowy formularz Windows Forms.
- Wybór kierunku i dystansu
- Integracja z komendami
- **Kategorie:** Windows Forms, User Input

### [Run External Command From Other External Command](./DOCS/21_Run_Command_From_Command.md)
**Plik:** `Run+External+Command+From+Other+External+Command`
**Typ:** Kod C#
Uruchamianie komend z innych komend.
- Refaktoryzacja kodu
- Ponowne użycie metod
- **Kategorie:** Code Reuse, Command Execution

---

## Queries i Filtrowanie

### [Finding Nearest Level Below A Z Value](./DOCS/22_Finding_Nearest_Level.md)
**Plik:** `Finding+Nearest+Level+Below+A+Z+Value+`
**Typ:** Kod C#
Dwie metody wyszukiwania poziomów.
- Podejście foreach (tradycyjne)
- Podejście LINQ (nowoczesne)
- **Kategorie:** LINQ, Query, Comparison

### [Nearest Column](./DOCS/23_Nearest_Column.md)
**Plik:** `Nearest+Column`
**Typ:** Kod C#
Wyszukiwanie najbliższego słupa.
- Obliczanie odległości geometrycznej
- Obsługa pionowych i ukośnych słupów
- **Kategorie:** Structural Elements, Distance Calculation

### [Drafting Views With CAD Links](./DOCS/24_Drafting_Views_CAD_Links.md)
**Plik:** `drafting+views+that+contain+cad+links.txt`
**Typ:** Kod C#
Filtrowanie widoków drafting z importami CAD.
- Przykład LINQ z wyjaśnieniami
- FilteredElementCollector
- **Kategorie:** LINQ Tutorial, CAD Import

---

## Utility i Konfiguracja

### [Get Element Workset](./DOCS/25_Get_Element_Workset.md)
**Plik:** `Get+Element+Workset`
**Typ:** Kod C#
Pobranie informacji o worksetcie elementu.
- WorksetTable i Workset API
- Dla projektów współpracujących
- **Kategorie:** Worksharing, Element Properties

### [Location](./DOCS/26_Location.md)
**Plik:** `Location+`
**Typ:** Kod C#
Obsługa różnych typów lokalizacji elementów.
- LocationCurve dla elementów liniowych
- LocationPoint dla elementów punktowych
- **Kategorie:** Location, Geometry Properties

### [Reference Intersector](./DOCS/27_Reference_Intersector.md)
**Plik:** `Reference+Intersector+`
**Typ:** Kod C#
Wyszukiwanie elementów przecinających promień.
- ReferenceIntersector
- 3D Ray Casting
- **Kategorie:** Intersection, 3D View

### [Set Project Units](./DOCS/28_Set_Project_Units.md)
**Plik:** `Set+Project+Units.txt`
**Typ:** Kod C#
Ustawianie jednostek projektu.
- FormatOptions i DisplayUnitType
- Długość i objętość
- **Kategorie:** Project Settings, Units

### [Extensible Storage](./DOCS/29_Extensible_Storage.md)
**Plik:** `Extensible+Storage+`
**Typ:** Kod C#
Przechowywanie niestandardowych danych.
- Schema i Entity API
- Przechowywanie danych w elementach
- **Kategorie:** Custom Data, Storage API

### [Warnings](./DOCS/30_Warnings.md)
**Plik:** `Warnings`
**Typ:** Kod C#
Obsługa ostrzeżeń i błędów.
- `IFailuresPreprocessor`
- Filtrowanie ostrzeżeń
- **Kategorie:** Error Handling, Warnings

### [Delete All Views](./DOCS/31_Delete_All_Views.md)
**Plik:** `Delete+All+Views`
**Typ:** Kod C#
Usuwanie wszystkich widoków projektu.
- Tworzenie widoku rezerwowego
- Obsługa wyłączeń
- **Kategorie:** View Management, Cleanup

### [Deletion Elements](./DOCS/32_Deletion_Elements.md)
**Plik:** `Deletion+Elements`
**Typ:** Kod C#
Wyświetlanie elementów zależnych.
- Analiza zależności
- Transakcje wycofywane (RollBack)
- **Kategorie:** Dependencies, Analysis

### [Boost Your BIM](./DOCS/33_Boost_Your_BIM.md)
**Plik:** `Boost+Your+BIM`
**Typ:** XML (Manifest)
Plik konfiguracyjny dodatku Revit.
- Manifest dodatku Application
- Referencja do biblioteki DLL
- **Kategorie:** Add-in Configuration, Manifest

### [Learn The Revit API Visual Studio Files](./DOCS/34_Learn_Revit_API_Files.md)
**Plik:** `Learn+The+Revit+API+Visual+Studio+Files+`
**Typ:** Archiwum ZIP
Kompletny projekt Visual Studio.
- Plik `LearnTheRevitAPI.sln`
- Struktura projektu edukacyjnego
- **Kategorie:** Project Template, Education

---

## Statystyka Skryptów

| Kategoria | Liczba | Procent |
|-----------|--------|--------|
| Kod C# (bez rozszerzenia) | 24 | 64,9% |
| Pliki .txt | 5 | 13,5% |
| Pliki .cs | 1 | 2,7% |
| Pliki .xml | 1 | 2,7% |
| Archiwum .zip | 1 | 2,7% |
| **RAZEM** | **37** | **100%** |

---

## Kategorie Funkcjonalne

### Po Typie Funkcjonalności

| Kategoria | Liczba Skryptów |
|-----------|-----------------|
| Zarządzanie Zaznaczeniami | 5 |
| Tworzenie/Edycja Geometrii | 4 |
| Tworzenie Rodzin | 3 |
| Obsługa Zdarzeń | 3 |
| Interfejs Użytkownika | 7 |
| Queries i Filtrowanie | 3 |
| Utility i Konfiguracja | 10 |

---

## Wymagania i Zależności

### Minimalny Zestaw
- **Revit API SDK** - dla wszystkich skryptów
- **.NET Framework / .NET Core** - zależy od wersji Revit
- **Visual Studio** - do kompilacji

### Specjalne Wymagania

**Dla skryptów UI:**
- Windows Forms (komponentu My New Form)
- Ribbon API

**Dla skryptów geometrycznych:**
- Analysis Visualization Framework (AVF)

**Dla skryptów współpracujących:**
- Worksharing Database

**Dla skryptów 3D:**
- 3D View aktywny (ReferenceIntersector)

---

## Najlepsze Praktyki Zawarte w Skryptach

1. **Obsługa Transakcji** - bezpieczne modyfikacje dokumentu
2. **Error Handling** - obsługa wyjątków i ostrzeżeń
3. **Filtrowanie** - FilteredElementCollector
4. **LINQ** - moderne podejście do queries
5. **Eventy** - rejestracja i obsługa zdarzeń
6. **UI Design** - wstążka, przyciski, dialogi
7. **Geometria** - praca z liniami, ścianami, powierzchniami
8. **Worksharing** - projekty współpracujące
9. **Refaktoryzacja** - ponowne użycie kodu
10. **Validacja** - sprawdzanie danych wejściowych

---

## Jak Używać Tej Dokumentacji

1. **Szukasz konkretnej funkcjonalności?** - Skorzystaj ze spisu treści
2. **Chcesz się nauczyć od podstaw?** - Zacznij od sekcji "Zarządzanie Zaznaczeniami"
3. **Potrzebujesz UI?** - Przejdź do sekcji "Interfejs Użytkownika"
4. **Pracujesz z geometrią?** - Sekcja "Tworzenie i Edycja Geometrii"
5. **Integrujesz zdarzenia?** - Sekcja "Obsługa Zdarzeń"

---

## Wersja i Historia

- **Ostatnia aktualizacja:** 2025-11-12
- **Wersja Revit:** 2016+ (kompatybilne z wersją skryptu)
- **Status:** Kompletna dokumentacja wszystkich 37 skryptów

---

## Kontakt i Wsparcie

Dla pytań dotyczących dokumentacji lub samych skryptów:
- Przejrzyj pliki w folderze `DOCS/`
- Sprawdź komentarze w kodzie źródłowym
- Zapoznaj się z przykładami w projektach Visual Studio

---

**Dokument automatycznie generowany na podstawie analizy kodu źródłowego.**
