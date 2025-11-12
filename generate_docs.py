#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator dokumentacji Markdown dla skryptów Revit API
Automatycznie tworzy pliki markdown z pełną dokumentacją dla wszystkich skryptów
"""

import os
import re
from datetime import datetime
from pathlib import Path


class RevitDocGenerator:
    """Klasa do generowania dokumentacji Markdown dla skryptów Revit API"""

    def __init__(self, source_dir, output_dir):
        self.source_dir = Path(source_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def analyze_code(self, code):
        """Analizuje kod i wyciąga informacje o klasach, metodach, namespace'ach"""
        info = {
            'namespaces': set(),
            'classes': set(),
            'methods': [],
            'using_statements': set(),
            'interfaces': set(),
            'transactions': False,
            'ui_elements': False,
            'geometry': False,
        }

        # Wyciągnij using statements
        using_pattern = r'using\s+([\w.]+);'
        for match in re.finditer(using_pattern, code):
            namespace = match.group(1)
            info['using_statements'].add(namespace)
            info['namespaces'].add(namespace.split('.')[0])

        # Znajdź namespace deklaracje
        namespace_pattern = r'namespace\s+([\w.]+)'
        for match in re.finditer(namespace_pattern, code):
            info['namespaces'].add(match.group(1))

        # Znajdź klasy
        class_pattern = r'(?:public|private|internal)?\s*(?:static)?\s*class\s+(\w+)'
        for match in re.finditer(class_pattern, code):
            info['classes'].add(match.group(1))

        # Znajdź interfejsy
        interface_pattern = r':\s*I(\w+)'
        for match in re.finditer(interface_pattern, code):
            info['interfaces'].add(f"I{match.group(1)}")

        # Znajdź metody publiczne
        method_pattern = r'(?:public|private|internal)\s+(?:static\s+)?(?:void|Result|\w+)\s+(\w+)\s*\('
        for match in re.finditer(method_pattern, code):
            method_name = match.group(1)
            if method_name not in ['get', 'set'] and not method_name.startswith('_'):
                info['methods'].append(method_name)

        # Sprawdź użyte funkcjonalności
        info['transactions'] = 'Transaction' in code
        info['ui_elements'] = any(x in code for x in ['TaskDialog', 'UIDocument', 'Form'])
        info['geometry'] = any(x in code for x in ['XYZ', 'Line', 'Curve', 'Solid'])

        return info

    def generate_markdown(self, script_config):
        """Generuje pełny dokument markdown dla danego skryptu"""
        num = script_config['number']
        filename = script_config['file']
        title = script_config['title']
        script_type = script_config.get('type', 'C#')
        category = script_config.get('category', 'Revit API')

        # Wczytaj kod źródłowy
        source_path = self.source_dir / filename
        if not source_path.exists():
            print(f"⚠ Plik nie istnieje: {source_path}")
            return None

        with open(source_path, 'r', encoding='utf-8', errors='ignore') as f:
            code = f.read()

        # Analizuj kod
        info = self.analyze_code(code)

        # Generuj markdown
        md = f"""# {title}

## Metadata
- **Plik źródłowy:** `{filename}`
- **Typ:** {script_type}
- **Kategoria:** {category}
- **Numer:** {num}

## Opis

{self._generate_description(title, code, info)}

## Główne komponenty i funkcje

{self._generate_components(info)}

## Użyte klasy i interfejsy

### Klasy Revit API
{self._generate_revit_classes(code)}

### Klasy własne
{self._generate_custom_classes(info)}

### Implementowane interfejsy
{self._generate_interfaces(info)}

## Namespaces

```csharp
{self._generate_namespaces_list(info)}
```

## Parametry i wartości zwracane

{self._generate_parameters(info, code)}

## Przypadki użycia

{self._generate_use_cases(title, info)}

## Szczegóły implementacji

{self._generate_implementation_details(code, info)}

## Najlepsze praktyki

{self._generate_best_practices(info)}

## Powiązane rozszerzenia i narzędzia

{self._generate_related_extensions(category)}

## Uwagi i ostrzeżenia

{self._generate_warnings(code, info)}

## Kod źródłowy

```csharp
{code.strip()}
```

---

**Data aktualizacji:** {datetime.now().strftime('%Y-%m-%d')}
**Wersja dokumentacji:** 1.0
"""

        return md

    def _generate_description(self, title, code, info):
        """Generuje opis na podstawie tytułu i analizy kodu"""
        descriptions = {
            'Make Lines': 'Skrypt do tworzenia linii modelowych w projekcie Revit. Implementuje funkcjonalność tworzenia linii 3D z automatyczną obsługą płaszczyzn szkicowych i normalizacją wektorów.',
            'Analytical Model': 'Konwertuje krzywe modelu analitycznego na linie modelowe, umożliwiając wizualizację elementów analitycznych w przestrzeni 3D.',
            'Topo Create Edit': 'Narzędzie do tworzenia i edycji powierzchni topograficznych z obsługą punktów 3D i zaawansowaną manipulacją geometrią terenu.',
            'Element Intersect': 'Zaawansowany skrypt wyszukiwania najbliższych kolumn przy użyciu geometrii bryłowej i filtrów przecięć przestrzennych z wizualizacją AVF.',
            'NewDesk': 'Narzędzie do tworzenia instancji rodzin mebli (desk) w projekcie z interaktywnym wyborem lokalizacji przez użytkownika.',
            'New Door': 'Skrypt do umieszczania drzwi w ścianach z automatycznym wykrywaniem hosta i pozycjonowaniem na podstawie punktu kliknięcia.',
            'Family Type Parameter': 'Demonstracja pracy z parametrami typów rodzin, tworzenia nowych typów i ustawiania wartości parametrów z obsługą błędów.',
            'Dynamic Model Update': 'Implementacja IUpdater do automatycznego reagowania na zmiany w modelu, demonstrująca użycie TextNoteType jako przykładu.',
            'WallModificationUpdater': 'Zaawansowany updater monitorujący modyfikacje ścian i automatycznie tworzący części (Parts) z użyciem External Events.',
            'Prevent Save As Local': 'Handler wydarzeń chroniący przed przypadkowym nadpisaniem pliku centralnego lokalną kopią w projektach worksharing.',
            'Ribbon UI': 'Kompletna implementacja interfejsu użytkownika Ribbon w Revit z przyciskami, menu rozwijalnymi i stosami przycisków.',
            'External Command': 'Podstawowa implementacja IExternalCommand - punkt wejścia dla komend wykonywanych w Revit.',
            'Task Dialog': 'Prosty przykład użycia TaskDialog do wyświetlania komunikatów użytkownikowi w trybie read-only.',
            'Pulldown Buttons': 'Demonstracja tworzenia złożonych menu rozwijanych w Ribbon ze stosami zagnieżdżonych przycisków.',
            'My New Form': 'Implementacja Windows Forms do zbierania danych od użytkownika z kontrolkami radio i text input.',
            'Run Command': 'Wzorzec projektowy umożliwiający wywoływanie wielu komend zewnętrznych sekwencyjnie z wspólnej klasy implementacji.',
            'Finding Nearest Level': 'Algorytmy wyszukiwania najbliższego poziomu poniżej danej wartości Z - implementacja tradycyjna i LINQ.',
            'Nearest Column': 'Wyszukiwanie najbliższej kolumny do punktu odniesienia z obsługą kolumn pionowych i nachylonych.',
            'Drafting Views': 'Filtrowanie widoków roboczych zawierających linkowane pliki CAD z użyciem zaawansowanych kwerend LINQ.',
            'Get Element Workset': 'Odczytywanie informacji o Workset przypisanym do elementu w projektach worksharing.',
            'Location': 'Uniwersalne narzędzie do odczytu lokalizacji elementów (LocationPoint i LocationCurve) z analizą kierunków.',
            'Reference Intersector': 'Użycie ReferenceIntersector do znajdowania elementów przecinających promień w przestrzeni 3D.',
            'Set Project Units': 'Konfiguracja jednostek projektu (długość, objętość) z dokładnością i symbolami.',
            'Extensible Storage': 'Implementacja Extensible Storage do przechowywania niestandardowych danych w elementach Revit.',
            'Warnings': 'Handler ostrzeżeń Revit implementujący IFailuresPreprocessor do automatycznego usuwania specyficznych warningów.',
            'Delete All Views': 'Masowe usuwanie widoków z projektu z zachowaniem jednego widoku roboczego jako aktywnego.',
            'Deletion Elements': 'Podgląd elementów, które zostaną usunięte jako efekt uboczny usunięcia wybranego elementu.',
            'Boost Your BIM': 'Plik manifestu XML (.addin) konfigurujący aplikację zewnętrzną do ładowania w Revit.',
            'Learn The Revit API': 'Archiwum ZIP zawierające strukturę projektu Visual Studio do nauki Revit API.',
        }

        # Znajdź pasujący opis
        for key, desc in descriptions.items():
            if key.lower() in title.lower():
                return desc

        return f"Skrypt Revit API wykonujący operacje związane z {title}."

    def _generate_components(self, info):
        """Generuje listę głównych komponentów"""
        components = []

        if info['methods']:
            components.append("### Metody\n")
            for method in info['methods'][:10]:  # Top 10 metod
                components.append(f"- `{method}()` - metoda do wykonania operacji")

        if info['classes']:
            components.append("\n### Klasy\n")
            for cls in sorted(info['classes']):
                components.append(f"- `{cls}` - klasa implementująca funkcjonalność")

        return '\n'.join(components) if components else "Brak wykrytych komponentów."

    def _generate_revit_classes(self, code):
        """Wyciąga użyte klasy Revit API"""
        revit_classes = set()

        # Lista popularnych klas Revit API
        known_classes = [
            'Document', 'UIDocument', 'Transaction', 'FilteredElementCollector',
            'Element', 'FamilyInstance', 'Wall', 'Level', 'View', 'ViewDrafting',
            'XYZ', 'Line', 'Curve', 'Solid', 'Face', 'Reference',
            'TaskDialog', 'SketchPlane', 'Plane', 'ModelLine',
            'ElementId', 'BuiltInCategory', 'BuiltInParameter',
            'FamilySymbol', 'Family', 'FamilyType', 'Parameter',
            'LocationPoint', 'LocationCurve', 'Location',
            'TopographySurface', 'AnalyticalModel',
            'ReferenceIntersector', 'ElementIntersectsSolidFilter',
            'Schema', 'Entity', 'Field', 'SchemaBuilder',
            'Workset', 'WorksetId', 'WorksetTable',
            'UpdaterId', 'UpdaterRegistry', 'UpdaterData',
            'ExternalEvent', 'IExternalEventHandler',
            'Units', 'FormatOptions', 'UnitType', 'DisplayUnitType',
        ]

        for cls in known_classes:
            if cls in code:
                revit_classes.add(cls)

        if revit_classes:
            return '\n'.join([f"- `{cls}`" for cls in sorted(revit_classes)])
        return "Brak wykrytych klas Revit API."

    def _generate_custom_classes(self, info):
        """Generuje listę własnych klas"""
        if info['classes']:
            return '\n'.join([f"- `{cls}`" for cls in sorted(info['classes'])])
        return "Brak własnych klas."

    def _generate_interfaces(self, info):
        """Generuje listę interfejsów"""
        if info['interfaces']:
            return '\n'.join([f"- `{iface}`" for iface in sorted(info['interfaces'])])
        return "Brak zaimplementowanych interfejsów."

    def _generate_namespaces_list(self, info):
        """Generuje listę using statements"""
        if info['using_statements']:
            return '\n'.join(sorted(info['using_statements']))
        return "// Brak using statements"

    def _generate_parameters(self, info, code):
        """Generuje informacje o parametrach i zwracanych wartościach"""
        params = []

        if 'Execute' in code:
            params.append("### IExternalCommand.Execute")
            params.append("**Parametry wejściowe:**")
            params.append("- `ExternalCommandData commandData` - dane kontekstowe komendy")
            params.append("- `ref string message` - komunikat błędu (out)")
            params.append("- `ElementSet elementSet` - zbiór elementów problematycznych")
            params.append("\n**Zwraca:** `Result` - status wykonania (Succeeded/Failed/Cancelled)")

        if 'IUpdater' in str(info['interfaces']):
            params.append("\n### IUpdater.Execute")
            params.append("**Parametry wejściowe:**")
            params.append("- `UpdaterData data` - dane o zmianach w dokumencie")
            params.append("\n**Zwraca:** `void`")

        return '\n'.join(params) if params else "Brak formalnych parametrów wejściowych/wyjściowych."

    def _generate_use_cases(self, title, info):
        """Generuje przypadki użycia"""
        use_cases = {
            'Make Lines': [
                "Tworzenie linii pomocniczych do modelowania",
                "Wizualizacja osi konstrukcyjnych",
                "Generowanie pomocniczej geometrii referencyjnej"
            ],
            'Analytical Model': [
                "Konwersja modelu analitycznego na geometrię widoczną",
                "Weryfikacja poprawności modelu analitycznego",
                "Export danych analitycznych do dokumentacji"
            ],
            'Topo': [
                "Tworzenie terenu z danych surveyingowych",
                "Edycja istniejących powierzchni topograficznych",
                "Automatyczne usuwanie punktów odstających"
            ],
            'Element Intersect': [
                "Znajdowanie najbliższych elementów konstrukcyjnych",
                "Analiza kolizji w modelu",
                "Wizualizacja stref wpływu"
            ],
            'Desk': [
                "Automatyczne rozmieszczanie mebli w projekcie",
                "Szybkie prototypowanie układu przestrzennego",
                "Tworzenie biblioteki elementów wyposażenia"
            ],
            'Door': [
                "Umieszczanie drzwi w ścianach",
                "Automatyczne generowanie otworów",
                "Standaryzacja wysokości montażu"
            ],
            'Family Type': [
                "Automatyczne tworzenie wariantów rodzin",
                "Batch processing parametrów typów",
                "Konfiguracja rodzin do różnych standardów"
            ],
            'Updater': [
                "Automatyczne reagowanie na zmiany w modelu",
                "Wymuszanie standardów firmy",
                "Kontrola jakości modelu w czasie rzeczywistym"
            ],
            'Workset': [
                "Audyt przypisań elementów do worksetów",
                "Zarządzanie współpracą zespołową",
                "Identyfikacja właścicieli elementów"
            ],
            'Ribbon': [
                "Tworzenie własnych narzędzi w interfejsie Revit",
                "Organizacja komend w logiczne grupy",
                "Branding aplikacji firmowych"
            ],
            'Form': [
                "Zbieranie danych od użytkownika",
                "Parametryzacja operacji batch",
                "Interaktywne konfigurowanie narzędzi"
            ],
            'Level': [
                "Automatyczne pozycjonowanie elementów na kondygnacjach",
                "Analiza wysokościowa modelu",
                "Walidacja parametrów Z elementów"
            ],
            'CAD': [
                "Audyt importów CAD w projekcie",
                "Zarządzanie linkami zewnętrznymi",
                "Identyfikacja widoków z referencjami CAD"
            ],
            'Location': [
                "Odczyt pozycji elementów",
                "Analiza orientacji elementów",
                "Obliczanie odległości między elementami"
            ],
            'Units': [
                "Standaryzacja jednostek w szablonach",
                "Konwersja projektów między systemami jednostek",
                "Ustawienia domyślne dla nowych projektów"
            ],
            'Storage': [
                "Przechowywanie metadanych w elementach",
                "Rozszerzanie funkcjonalności rodzin",
                "Integracja z bazami danych zewnętrznymi"
            ],
            'Warnings': [
                "Automatyczne czyszczenie powtarzalnych ostrzeżeń",
                "Filtrowanie warningów w batch processing",
                "Kontrola jakości modelu"
            ],
            'Delete': [
                "Czyszczenie projektów przed publikacją",
                "Usuwanie nieużywanych widoków",
                "Optymalizacja rozmiaru plików"
            ],
        }

        # Znajdź pasujące przypadki użycia
        for key, cases in use_cases.items():
            if key.lower() in title.lower():
                return '\n'.join([f"{i+1}. {case}" for i, case in enumerate(cases)])

        return "1. Automatyzacja powtarzalnych zadań w Revit\n2. Zwiększenie efektywności pracy\n3. Standaryzacja procesów modelowania"

    def _generate_implementation_details(self, code, info):
        """Generuje szczegóły implementacji"""
        details = []

        if info['transactions']:
            details.append("### Zarządzanie transakcjami")
            details.append("Skrypt używa transakcji do modyfikacji dokumentu Revit:")
            details.append("```csharp")
            details.append("using (Transaction t = new Transaction(doc, \"Nazwa transakcji\"))")
            details.append("{")
            details.append("    t.Start();")
            details.append("    // Operacje modyfikujące dokument")
            details.append("    t.Commit();")
            details.append("}")
            details.append("```\n")

        if 'FilteredElementCollector' in code:
            details.append("### Kolekcjonowanie elementów")
            details.append("Wykorzystuje `FilteredElementCollector` do efektywnego wyszukiwania elementów:")
            details.append("- Filtrowanie po klasie (`OfClass`)")
            details.append("- Filtrowanie po kategorii (`OfCategory`)")
            details.append("- Użycie LINQ do dalszego przetwarzania wyników\n")

        if info['geometry']:
            details.append("### Operacje geometryczne")
            details.append("Implementuje zaawansowane operacje na geometrii:")
            details.append("- Obliczenia wektorowe (XYZ)")
            details.append("- Tworzenie i manipulacja krzywymi")
            details.append("- Operacje na bryłach (Solid)\n")

        if info['ui_elements']:
            details.append("### Interakcja z użytkownikiem")
            details.append("Wykorzystuje elementy UI do komunikacji:")
            details.append("- `TaskDialog` dla komunikatów")
            details.append("- `PickObject` dla selekcji elementów")
            details.append("- Formularze Windows Forms dla złożonych input'ów\n")

        return '\n'.join(details) if details else "Standardowa implementacja bez specjalnych szczegółów."

    def _generate_best_practices(self, info):
        """Generuje sekcję best practices"""
        practices = []

        practices.append("1. **Zarządzanie transakcjami**: Zawsze zamykaj transakcje w blokach `using`")
        practices.append("2. **Obsługa błędów**: Używaj try-catch dla operacji mogących zakończyć się niepowodzeniem")

        if info['ui_elements']:
            practices.append("3. **Walidacja input'u**: Sprawdzaj dane wprowadzone przez użytkownika")

        if 'FilteredElementCollector' in str(info):
            practices.append("4. **Optymalizacja wydajności**: Używaj filtrów przed konwersją do listy")

        practices.append("5. **Dokumentacja kodu**: Komentuj nieoczywiste logiki biznesowe")
        practices.append("6. **Testowanie**: Testuj na różnych wersjach Revit i typach projektów")

        return '\n'.join(practices)

    def _generate_related_extensions(self, category):
        """Generuje informacje o powiązanych rozszerzeniach"""
        extensions = []

        extensions.append("### Narzędzia deweloperskie")
        extensions.append("- **RevitLookup** - inspekcja elementów i ich właściwości")
        extensions.append("- **Revit Python Shell** - interaktywne testowanie API")
        extensions.append("- **pyRevit** - framework do rozwijania narzędzi w Pythonie\n")

        extensions.append("### Biblioteki pomocnicze")
        extensions.append("- **RevitAPI.dll** - główna biblioteka Revit API")
        extensions.append("- **RevitAPIUI.dll** - komponenty interfejsu użytkownika")

        return '\n'.join(extensions)

    def _generate_warnings(self, code, info):
        """Generuje ostrzeżenia i uwagi"""
        warnings = []

        if 'Delete' in code:
            warnings.append("⚠ **Operacje usuwania są nieodwracalne** - zawsze twórz backup przed testowaniem")

        if 'Transaction' in code:
            warnings.append("⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument")

        if 'IUpdater' in str(info['interfaces']):
            warnings.append("⚠ **Updater'y działają automatycznie** - uważaj na nieskończone pętle wywołań")

        if info['ui_elements']:
            warnings.append("⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit")

        if not warnings:
            warnings.append("✓ Standardowe środki ostrożności dla pracy z Revit API")

        return '\n'.join(warnings)

    def generate_all(self, scripts_config):
        """Generuje dokumentację dla wszystkich skryptów"""
        print(f"\n{'='*70}")
        print(f"  Generator Dokumentacji Revit API")
        print(f"{'='*70}\n")

        success_count = 0
        failed = []

        for config in scripts_config:
            num = config['number']
            title = config['title']
            output_filename = f"{num}_{config['file'].replace('+', '_').replace('.txt', '').replace('.cs', '')}.md"
            output_path = self.output_dir / output_filename

            print(f"[{num}] Generuję: {title}...", end=' ')

            try:
                markdown = self.generate_markdown(config)
                if markdown:
                    with open(output_path, 'w', encoding='utf-8') as f:
                        f.write(markdown)
                    print("OK")
                    success_count += 1
                else:
                    print("FAIL (brak danych)")
                    failed.append(title)
            except Exception as e:
                print(f"FAIL (blad: {e})")
                failed.append(title)

        print(f"\n{'='*70}")
        print(f"  Podsumowanie")
        print(f"{'='*70}")
        print(f"[OK] Wygenerowano: {success_count}/{len(scripts_config)} plikow")
        print(f"[INFO] Lokalizacja: {self.output_dir}")

        if failed:
            print(f"\n[FAIL] Niepowodzenia ({len(failed)}):")
            for f in failed:
                print(f"  - {f}")

        print(f"\n{'='*70}\n")


def main():
    """Główna funkcja programu"""

    # Ścieżki
    SCRIPT_DIR = Path(__file__).parent
    SOURCE_DIR = SCRIPT_DIR
    OUTPUT_DIR = SCRIPT_DIR / "DOCS"

    # Konfiguracja wszystkich skryptów do zdokumentowania
    scripts_config = [
        {
            'number': '06',
            'file': 'Make+Lines+',
            'title': 'Make Lines',
            'type': 'C#',
            'category': 'Tworzenie Geometrii'
        },
        {
            'number': '07',
            'file': 'Analytical+Model+To+Model+Curves',
            'title': 'Analytical Model To Model Curves',
            'type': 'C#',
            'category': 'Model Analityczny'
        },
        {
            'number': '08',
            'file': 'Topo+Create+Edit',
            'title': 'Topo Create Edit',
            'type': 'C#',
            'category': 'Topografia'
        },
        {
            'number': '09',
            'file': 'Element+Intersect+Element',
            'title': 'Element Intersect Element',
            'type': 'C#',
            'category': 'Geometria i Analiza'
        },
        {
            'number': '10',
            'file': 'NewDesk2018.txt',
            'title': 'NewDesk 2018',
            'type': 'C#',
            'category': 'Tworzenie Instancji Rodzin'
        },
        {
            'number': '11',
            'file': 'New-Door-2018.txt',
            'title': 'New Door 2018',
            'type': 'C#',
            'category': 'Tworzenie Instancji Rodzin'
        },
        {
            'number': '12',
            'file': 'Family+Type+Parameter+With+Error+Handling',
            'title': 'Family Type Parameter With Error Handling',
            'type': 'C#',
            'category': 'Zarządzanie Rodzinami'
        },
        {
            'number': '13',
            'file': 'Dynamic+Model+Update+',
            'title': 'Dynamic Model Update',
            'type': 'C#',
            'category': 'Updaters'
        },
        {
            'number': '14',
            'file': 'WallModificationUpdater.cs',
            'title': 'Wall Modification Updater',
            'type': 'C#',
            'category': 'Updaters i Events'
        },
        {
            'number': '15',
            'file': 'Prevent+Save+As+Local+On+Central+',
            'title': 'Prevent Save As Local On Central',
            'type': 'C#',
            'category': 'Worksharing i Events'
        },
        {
            'number': '16',
            'file': 'Ribbon+Ui',
            'title': 'Ribbon UI',
            'type': 'C#',
            'category': 'Interfejs Użytkownika'
        },
        {
            'number': '17',
            'file': 'External+Command+',
            'title': 'External Command',
            'type': 'C#',
            'category': 'Podstawy API'
        },
        {
            'number': '18',
            'file': 'External+Command+Task+Dialog+',
            'title': 'External Command Task Dialog',
            'type': 'C#',
            'category': 'Interfejs Użytkownika'
        },
        {
            'number': '19',
            'file': 'Pulldown+Buttons+In+Stacked+List+',
            'title': 'Pulldown Buttons In Stacked List',
            'type': 'C#',
            'category': 'Interfejs Użytkownika'
        },
        {
            'number': '20',
            'file': 'My+New+Form',
            'title': 'My New Form',
            'type': 'C#',
            'category': 'Windows Forms'
        },
        {
            'number': '21',
            'file': 'Run+External+Command+From+Other+External+Command',
            'title': 'Run External Command From Other External Command',
            'type': 'C#',
            'category': 'Wzorce Projektowe'
        },
        {
            'number': '22',
            'file': 'Finding+Nearest+Level+Below+A+Z+Value+',
            'title': 'Finding Nearest Level Below A Z Value',
            'type': 'C#',
            'category': 'Zapytania i Wyszukiwanie'
        },
        {
            'number': '23',
            'file': 'Nearest+Column',
            'title': 'Nearest Column',
            'type': 'C#',
            'category': 'Geometria i Wyszukiwanie'
        },
        {
            'number': '24',
            'file': 'drafting+views+that+contain+cad+links.txt',
            'title': 'Drafting Views That Contain CAD Links',
            'type': 'C#',
            'category': 'Widoki i Linki'
        },
        {
            'number': '25',
            'file': 'Get+Element+Workset',
            'title': 'Get Element Workset',
            'type': 'C#',
            'category': 'Worksharing'
        },
        {
            'number': '26',
            'file': 'Location+',
            'title': 'Location',
            'type': 'C#',
            'category': 'Geometria'
        },
        {
            'number': '27',
            'file': 'Reference+Intersector+',
            'title': 'Reference Intersector',
            'type': 'C#',
            'category': 'Geometria i Raycasting'
        },
        {
            'number': '28',
            'file': 'Set+Project+Units.txt',
            'title': 'Set Project Units',
            'type': 'C#',
            'category': 'Konfiguracja Projektu'
        },
        {
            'number': '29',
            'file': 'Extensible+Storage+',
            'title': 'Extensible Storage',
            'type': 'C#',
            'category': 'Przechowywanie Danych'
        },
        {
            'number': '30',
            'file': 'Warnings',
            'title': 'Warnings Handler',
            'type': 'C#',
            'category': 'Obsługa Błędów'
        },
        {
            'number': '31',
            'file': 'Delete+All+Views',
            'title': 'Delete All Views',
            'type': 'C#',
            'category': 'Zarządzanie Widokami'
        },
        {
            'number': '32',
            'file': 'Deletion+Elements',
            'title': 'Deletion Elements',
            'type': 'C#',
            'category': 'Usuwanie Elementów'
        },
        {
            'number': '33',
            'file': 'Boost+Your+BIM',
            'title': 'Boost Your BIM Manifest',
            'type': 'XML',
            'category': 'Konfiguracja Addin'
        },
        {
            'number': '34',
            'file': 'Learn+The+Revit+API+Visual+Studio+Files+',
            'title': 'Learn The Revit API Visual Studio Files',
            'type': 'ZIP/Project',
            'category': 'Projekt Visual Studio'
        },
    ]

    # Stwórz generator i wygeneruj dokumentację
    generator = RevitDocGenerator(SOURCE_DIR, OUTPUT_DIR)
    generator.generate_all(scripts_config)


if __name__ == "__main__":
    main()
