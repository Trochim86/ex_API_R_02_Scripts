# Pulldown Buttons In Stacked List

## Metadata
- **Plik źródłowy:** `Pulldown+Buttons+In+Stacked+List+`
- **Typ:** C#
- **Kategoria:** Interfejs Użytkownika
- **Numer:** 19

## Opis

Demonstracja tworzenia złożonych menu rozwijanych w Ribbon ze stosami zagnieżdżonych przycisków.

## Główne komponenty i funkcje

Brak wykrytych komponentów.

## Użyte klasy i interfejsy

### Klasy Revit API
Brak wykrytych klas Revit API.

### Klasy własne
Brak własnych klas.

### Implementowane interfejsy
Brak zaimplementowanych interfejsów.

## Namespaces

```csharp
// Brak using statements
```

## Parametry i wartości zwracane

Brak formalnych parametrów wejściowych/wyjściowych.

## Przypadki użycia

1. Automatyzacja powtarzalnych zadań w Revit
2. Zwiększenie efektywności pracy
3. Standaryzacja procesów modelowania

## Szczegóły implementacji

Standardowa implementacja bez specjalnych szczegółów.

## Najlepsze praktyki

1. **Zarządzanie transakcjami**: Zawsze zamykaj transakcje w blokach `using`
2. **Obsługa błędów**: Używaj try-catch dla operacji mogących zakończyć się niepowodzeniem
5. **Dokumentacja kodu**: Komentuj nieoczywiste logiki biznesowe
6. **Testowanie**: Testuj na różnych wersjach Revit i typach projektów

## Powiązane rozszerzenia i narzędzia

### Narzędzia deweloperskie
- **RevitLookup** - inspekcja elementów i ich właściwości
- **Revit Python Shell** - interaktywne testowanie API
- **pyRevit** - framework do rozwijania narzędzi w Pythonie

### Biblioteki pomocnicze
- **RevitAPI.dll** - główna biblioteka Revit API
- **RevitAPIUI.dll** - komponenty interfejsu użytkownika

## Uwagi i ostrzeżenia

✓ Standardowe środki ostrożności dla pracy z Revit API

## Kod źródłowy

```csharp
string myRibbon = "Boost Your BIM";
application.CreateRibbonTab(myRibbon);

RibbonPanel panelA = application.CreateRibbonPanel(myRibbon, "A");

PulldownButtonData pullDownData1 = new PulldownButtonData("My PullDown1", "My PullDown1");
PulldownButtonData pullDownData2 = new PulldownButtonData("My PullDown2", "My PullDown2");
PulldownButtonData pullDownData3 = new PulldownButtonData("My PullDown3", "My PullDown3");
IList<RibbonItem> stackedList = panelA.AddStackedItems(pullDownData1, pullDownData2, pullDownData3);

// for brevity, this example reuses these 3 buttons in each dropdown
// in real life you would create new PushButtonData elements for each button in each dropdown
PushButtonData pbdataOne = new PushButtonData("1", "Item 1", dll, "BoostYourBIM.One");
PushButtonData pbdataTwo = new PushButtonData("2", "Item 2", dll, "BoostYourBIM.Two");
PushButtonData pbdataThree = new PushButtonData("3", "Item 3", dll, "BoostYourBIM.Three");

PulldownButton pullDownButton1 = (PulldownButton)stackedList[0];
PushButton mPushButton1 = pullDownButton1.AddPushButton(pbdataOne);
PushButton mPushButton2 = pullDownButton1.AddPushButton(pbdataTwo);
PushButton mPushButton3 = pullDownButton1.AddPushButton(pbdataThree);

PulldownButton pullDownButton2 = (PulldownButton)stackedList[1];
PushButton mPushButton21 = pullDownButton2.AddPushButton(pbdataOne);
PushButton mPushButton22 = pullDownButton2.AddPushButton(pbdataTwo);
PushButton mPushButton23 = pullDownButton2.AddPushButton(pbdataThree);

PulldownButton pullDownButton3 = (PulldownButton)stackedList[2];
PushButton mPushButton31 = pullDownButton3.AddPushButton(pbdataOne);
PushButton mPushButton32 = pullDownButton3.AddPushButton(pbdataTwo);
PushButton mPushButton33 = pullDownButton3.AddPushButton(pbdataThree);
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
