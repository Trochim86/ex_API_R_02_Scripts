# Wall Modification Updater

## Metadata
- **Plik źródłowy:** `WallModificationUpdater.cs`
- **Typ:** C#
- **Kategoria:** Updaters i Events
- **Numer:** 14

## Opis

Skrypt Revit API wykonujący operacje związane z Wall Modification Updater.

## Główne komponenty i funkcje

### Metody

- `Execute()` - metoda do wykonania operacji
- `GetUpdaterId()` - metoda do wykonania operacji
- `GetName()` - metoda do wykonania operacji
- `Execute()` - metoda do wykonania operacji
- `GetName()` - metoda do wykonania operacji
- `Raise()` - metoda do wykonania operacji
- `Execute()` - metoda do wykonania operacji

### Klasy

- `MyEventHandlerWallId` - klasa implementująca funkcjonalność
- `RevitEventWrapper` - klasa implementująca funkcjonalność
- `WallModificationUpdater` - klasa implementująca funkcjonalność

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `ElementId`
- `ExternalEvent`
- `IExternalEventHandler`
- `Line`
- `Solid`
- `TaskDialog`
- `Transaction`
- `UIDocument`
- `UpdaterData`
- `UpdaterId`
- `Wall`

### Klasy własne
- `MyEventHandlerWallId`
- `RevitEventWrapper`
- `WallModificationUpdater`

### Implementowane interfejsy
- `IExternalEventHandler`
- `IUpdater`

## Namespaces

```csharp
Autodesk.Revit.DB
Autodesk.Revit.UI
System
System.Collections.Generic
System.Linq
System.Text
System.Threading.Tasks
```

## Parametry i wartości zwracane

### IExternalCommand.Execute
**Parametry wejściowe:**
- `ExternalCommandData commandData` - dane kontekstowe komendy
- `ref string message` - komunikat błędu (out)
- `ElementSet elementSet` - zbiór elementów problematycznych

**Zwraca:** `Result` - status wykonania (Succeeded/Failed/Cancelled)

### IUpdater.Execute
**Parametry wejściowe:**
- `UpdaterData data` - dane o zmianach w dokumencie

**Zwraca:** `void`

## Przypadki użycia

1. Automatyczne reagowanie na zmiany w modelu
2. Wymuszanie standardów firmy
3. Kontrola jakości modelu w czasie rzeczywistym

## Szczegóły implementacji

### Zarządzanie transakcjami
Skrypt używa transakcji do modyfikacji dokumentu Revit:
```csharp
using (Transaction t = new Transaction(doc, "Nazwa transakcji"))
{
    t.Start();
    // Operacje modyfikujące dokument
    t.Commit();
}
```

### Operacje geometryczne
Implementuje zaawansowane operacje na geometrii:
- Obliczenia wektorowe (XYZ)
- Tworzenie i manipulacja krzywymi
- Operacje na bryłach (Solid)

### Interakcja z użytkownikiem
Wykorzystuje elementy UI do komunikacji:
- `TaskDialog` dla komunikatów
- `PickObject` dla selekcji elementów
- Formularze Windows Forms dla złożonych input'ów


## Najlepsze praktyki

1. **Zarządzanie transakcjami**: Zawsze zamykaj transakcje w blokach `using`
2. **Obsługa błędów**: Używaj try-catch dla operacji mogących zakończyć się niepowodzeniem
3. **Walidacja input'u**: Sprawdzaj dane wprowadzone przez użytkownika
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

⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument
⚠ **Updater'y działają automatycznie** - uważaj na nieskończone pętle wywołań
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
﻿using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace BoostYourBIMTerrificTools.PartsInModifiedWalls
{

    public class WallModificationUpdater : IUpdater
    {
        static AddInId m_appId;
        static UpdaterId m_updaterId;
        public WallModificationUpdater(AddInId id)
        {
            m_appId = id;
            m_updaterId = new UpdaterId(m_appId, new Guid("FA2BF6B7-4C06-42d4-97C1-D1B4EB497EFA"));
        }
        public void Execute(UpdaterData data)
        {
            Document doc = data.GetDocument();
            foreach (ElementId id in data.GetModifiedElementIds())
            {
                // PartUtils.CreateParts(doc, new List<ElementId> { id });
                // Does not work to call Regenerate here in the updater
                // Revit throws an exception with the message "External component has thrown an exception."
                // doc.Regenerate();
                
                if (doc.GetElement(id) is Wall)
                {
                    if (!PartUtils.AreElementsValidForCreateParts(doc, new List<ElementId> { id }))
                        continue;
                    new MyEventHandlerWallId().Raise(id);
                }
            }
        }
        string IUpdater.GetAdditionalInformation()
        { return ""; }
        ChangePriority IUpdater.GetChangePriority()
        { return ChangePriority.FloorsRoofsStructuralWalls; }
        public UpdaterId GetUpdaterId() { return m_updaterId; }
        string IUpdater.GetUpdaterName()
        { return "name"; }
    }

    public class MyEventHandlerWallId : RevitEventWrapper<ElementId>
    {
        public override void Execute(UIApplication uiApp, ElementId id)
        {
            Document doc = uiApp.ActiveUIDocument.Document;
            using (Transaction t = new Transaction(doc, "d"))
            {
                t.Start();
                PartUtils.CreateParts(doc, new List<ElementId> { id });

                // Need to call regenerate before calling GetAssociatedParts
                // If you don't, GetAssociatedParts won't return anything
                doc.Regenerate();

                List<ElementId> partIds = PartUtils.GetAssociatedParts(doc, id, false, false).ToList();
                List<string> partData = new List<string>();
                foreach (Part p in partIds.Select(q => doc.GetElement(q) as Part))
                {
                    Solid s = p.get_Geometry(new Options()).Where(q => q is Solid).Cast<Solid>().FirstOrDefault();
                    partData.Add(s.Volume + " - " + s.SurfaceArea);
                } 
                TaskDialog.Show("Wall ID = " + id.IntegerValue.ToString(), string.Join(Environment.NewLine, partData));
                t.RollBack();
            }
        }
        public string GetName()
        { return "name"; }
    }

    // from https://forums.autodesk.com/t5/revit-api-forum/externalevent-raise-should-accept-parameters/m-p/7912106#M30054
    abstract public class RevitEventWrapper<T>
      : IExternalEventHandler
    {
        private object @lock;
        private T savedArgs;
        private ExternalEvent revitEvent;

        public RevitEventWrapper()
        {
            revitEvent = ExternalEvent.Create(this);
            @lock = new object();
        }

        public void Execute(UIApplication app)
        {
            T args;

            lock (@lock)
            {
                args = savedArgs;
                savedArgs = default(T);
            }
            Execute(app, args);
        }

        public string GetName()
        { return GetType().Name; }

        public void Raise(T args)
        {
            lock (@lock)
            {
                savedArgs = args;
            }
            revitEvent.Raise();
        }

        abstract public void Execute(
          UIApplication app, T args);
    }


}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
