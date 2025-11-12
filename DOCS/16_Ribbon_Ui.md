# Ribbon UI

## Metadata
- **Plik źródłowy:** `Ribbon+Ui`
- **Typ:** C#
- **Kategoria:** Interfejs Użytkownika
- **Numer:** 16

## Opis

Kompletna implementacja interfejsu użytkownika Ribbon w Revit z przyciskami, menu rozwijalnymi i stosami przycisków.

## Główne komponenty i funkcje

### Metody

- `Execute()` - metoda do wykonania operacji
- `Execute()` - metoda do wykonania operacji
- `OnShutdown()` - metoda do wykonania operacji

### Klasy

- `One` - klasa implementująca funkcjonalność
- `Two` - klasa implementująca funkcjonalność
- `ribbonUI` - klasa implementująca funkcjonalność

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `Family`
- `TaskDialog`
- `Transaction`
- `UIDocument`

### Klasy własne
- `One`
- `Two`
- `ribbonUI`

### Implementowane interfejsy
- `IExternalApplication`
- `IExternalCommand`

## Namespaces

```csharp
Autodesk.Revit.DB
Autodesk.Revit.UI
System
System.Collections.Generic
System.IO
System.Linq
System.Text
System.Threading.Tasks
System.Windows.Media.Imaging
```

## Parametry i wartości zwracane

### IExternalCommand.Execute
**Parametry wejściowe:**
- `ExternalCommandData commandData` - dane kontekstowe komendy
- `ref string message` - komunikat błędu (out)
- `ElementSet elementSet` - zbiór elementów problematycznych

**Zwraca:** `Result` - status wykonania (Succeeded/Failed/Cancelled)

## Przypadki użycia

1. Tworzenie własnych narzędzi w interfejsie Revit
2. Organizacja komend w logiczne grupy
3. Branding aplikacji firmowych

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
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Media.Imaging;

namespace BoostYourBIM
{
    [Autodesk.Revit.Attributes.Transaction(Autodesk.Revit.Attributes.TransactionMode.Manual)]
    public class One : IExternalCommand
    {
        static AddInId appId = new AddInId(new Guid("B31111F3-772B-4207-8C1A-891689513353"));
        public Result Execute(ExternalCommandData commandData, ref string message, ElementSet elementSet)
        {
            Autodesk.Revit.ApplicationServices.Application app = commandData.Application.Application;
            Document doc = commandData.Application.ActiveUIDocument.Document;
            UIDocument uidoc = new UIDocument(doc);
            TaskDialog.Show("One", "One");
            return Result.Succeeded;
        }
    }

    [Autodesk.Revit.Attributes.Transaction(Autodesk.Revit.Attributes.TransactionMode.Manual)]
    public class Two : IExternalCommand
    {
        static AddInId appId = new AddInId(new Guid("A31111F3-772B-4207-8C1A-891689513353"));
        public Result Execute(ExternalCommandData commandData, ref string message, ElementSet elementSet)
        {
            Autodesk.Revit.ApplicationServices.Application app = commandData.Application.Application;
            Document doc = commandData.Application.ActiveUIDocument.Document;
            UIDocument uidoc = new UIDocument(doc);
            TaskDialog.Show("Two", "Two");
            return Result.Succeeded;
        }
    }

    class ribbonUI : IExternalApplication
    {
        // references to WindowsBase and System.Xaml are needed

        public Autodesk.Revit.UI.Result OnStartup(UIControlledApplication application)
        {
            string folderPath = @"C:\Users\harry_000\Documents\repos\BoostYourBIM\BoostYourBIM\bin\Debug";
            string dll = Path.Combine(folderPath, "BoostYourBIM.dll");

            string myRibbon = "Boost Your BIM";
            application.CreateRibbonTab(myRibbon);

            RibbonPanel panelA = application.CreateRibbonPanel(myRibbon, "A");
            RibbonPanel panelB = application.CreateRibbonPanel(myRibbon, "B");

            // Standard buttons

            PushButton btnOne = (PushButton)panelA.AddItem(new PushButtonData("One", "One", dll, "BoostYourBIM.One"));
            // need reference to PresentationCore to get access to the System.Windows.Media.Imaging namespace which includes BitmapImage
            btnOne.LargeImage = new BitmapImage(new Uri(Path.Combine(folderPath, "image32.png"), UriKind.Absolute));
            btnOne.Image = new BitmapImage(new Uri(Path.Combine(folderPath, "image16.png"), UriKind.Absolute));
            btnOne.ToolTipImage = new BitmapImage(new Uri(Path.Combine(folderPath, "thumbsUp.JPG"), UriKind.Absolute));
            btnOne.ToolTip = "Button One Tool Tip";
            btnOne.LongDescription = "This command is great. It is really great. Really really wonderful!";

            PushButton btnTwo = (PushButton)panelA.AddItem(new PushButtonData("Two", "Two", dll, "BoostYourBIM.Two"));
            btnTwo.LargeImage = new BitmapImage(new Uri("http://boostyourbim.files.wordpress.com/2013/08/note.png"));
            btnTwo.Image = new BitmapImage(new Uri("http://boostyourbim.files.wordpress.com/2013/08/notesmall.png"));

            // Pull down button

            PulldownButtonData pullDownData = new PulldownButtonData("My PullDown", "My PullDown");

            pullDownData.Image = new BitmapImage(new Uri(Path.Combine(folderPath, "image16.png"), UriKind.Absolute));
            pullDownData.LargeImage = new BitmapImage(new Uri(Path.Combine(folderPath, "image32.png"), UriKind.Absolute));
            PulldownButton pullDownButton = panelB.AddItem(pullDownData) as PulldownButton;

            PushButton btnTagAllByCategory = pullDownButton.AddPushButton(new PushButtonData("One", "Item One", dll, "BoostYourBIM.One"));
            PushButton btnTagAllBySelection = pullDownButton.AddPushButton(new PushButtonData("Two", "Item Two", dll, "BoostYourBIM.Two"));
            PushButton btnTagAllByFamily = pullDownButton.AddPushButton(new PushButtonData("Three", "Item Three", dll, "BoostYourBIM.Three"));

            // Stacked list

            PushButtonData dataHelp = new PushButtonData("Help", "Help", dll, "BoostYourBIM.help");
            PushButtonData dataAbout = new PushButtonData("About", "About", dll, "BoostYourBIM.about");
            PushButtonData dataFeedback = new PushButtonData("Feedback", "Feedback", dll, "BoostYourBIM.feedback");

            IList<RibbonItem> stackedList = panelB.AddStackedItems(dataHelp, dataAbout, dataFeedback);

            PushButton btnHelp = (PushButton)stackedList[0];
            btnHelp.LargeImage = new BitmapImage(new Uri(Path.Combine(folderPath, "image32.png"), UriKind.Absolute));
            btnHelp.Image = new BitmapImage(new Uri(Path.Combine(folderPath, "image16.png"), UriKind.Absolute));
            btnHelp.ToolTip = "Click for our web-based help";

            PushButton btnAbout = (PushButton)stackedList[1];
            btnAbout.LargeImage = new BitmapImage(new Uri(Path.Combine(folderPath, "image32.png"), UriKind.Absolute));
            btnAbout.Image = new BitmapImage(new Uri(Path.Combine(folderPath, "image16.png"), UriKind.Absolute));
            btnAbout.ToolTip = "About these tools";

            PushButton btnFeedback = (PushButton)stackedList[2];
            btnFeedback.LargeImage = new BitmapImage(new Uri(Path.Combine(folderPath, "image32.png"), UriKind.Absolute));
            btnFeedback.Image = new BitmapImage(new Uri(Path.Combine(folderPath, "image16.png"), UriKind.Absolute));
            btnFeedback.ToolTip = "Click to email us with your feedback";

            return Result.Succeeded;
        }

        public Result OnShutdown(UIControlledApplication application)
        {
            return Result.Succeeded;
        }
    }
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
