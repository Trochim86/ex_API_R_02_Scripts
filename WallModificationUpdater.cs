using Autodesk.Revit.DB;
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
