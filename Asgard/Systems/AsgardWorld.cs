using System.IO;
using Microsoft.Xna.Framework;
using Terraria;
using Terraria.ModLoader;
using Terraria.ModLoader.IO;

namespace Asgard.Systems
{
    /// <summary>World state: which bosses have fallen, and where each generated structure stands (tile coordinates).</summary>
    public class AsgardWorld : ModSystem
    {
        public static bool downedFenrir;
        public static bool downedNidhogg;
        public static bool downedSurtr;
        public static bool downedHel;
        public static Rectangle ValhallaHallArea;
        public static Rectangle HelsHollowArea;
        public static Rectangle YggdrasilArea;
        public static Rectangle StrandedLongshipArea;
        public static Rectangle NorneShrineArea;
        public static Rectangle HeimdallWatchtowerArea;
        public static Rectangle BifrostGateArea;
        public static Rectangle GiantsBarrowArea;

        public static bool InArea(Player player, Rectangle area)
        {
            return area.Width > 0 && area.Contains(player.Center.ToTileCoordinates());
        }

        public override void ClearWorld()
        {
            downedFenrir = false;
            downedNidhogg = false;
            downedSurtr = false;
            downedHel = false;
            ValhallaHallArea = Rectangle.Empty;
            HelsHollowArea = Rectangle.Empty;
            YggdrasilArea = Rectangle.Empty;
            StrandedLongshipArea = Rectangle.Empty;
            NorneShrineArea = Rectangle.Empty;
            HeimdallWatchtowerArea = Rectangle.Empty;
            BifrostGateArea = Rectangle.Empty;
            GiantsBarrowArea = Rectangle.Empty;
        }

        public override void SaveWorldData(TagCompound tag)
        {
            if (downedFenrir) { tag["downedFenrir"] = true; }
            if (downedNidhogg) { tag["downedNidhogg"] = true; }
            if (downedSurtr) { tag["downedSurtr"] = true; }
            if (downedHel) { tag["downedHel"] = true; }
            tag["ValhallaHallX"] = ValhallaHallArea.X;
            tag["ValhallaHallY"] = ValhallaHallArea.Y;
            tag["ValhallaHallW"] = ValhallaHallArea.Width;
            tag["ValhallaHallH"] = ValhallaHallArea.Height;
            tag["HelsHollowX"] = HelsHollowArea.X;
            tag["HelsHollowY"] = HelsHollowArea.Y;
            tag["HelsHollowW"] = HelsHollowArea.Width;
            tag["HelsHollowH"] = HelsHollowArea.Height;
            tag["YggdrasilX"] = YggdrasilArea.X;
            tag["YggdrasilY"] = YggdrasilArea.Y;
            tag["YggdrasilW"] = YggdrasilArea.Width;
            tag["YggdrasilH"] = YggdrasilArea.Height;
            tag["StrandedLongshipX"] = StrandedLongshipArea.X;
            tag["StrandedLongshipY"] = StrandedLongshipArea.Y;
            tag["StrandedLongshipW"] = StrandedLongshipArea.Width;
            tag["StrandedLongshipH"] = StrandedLongshipArea.Height;
            tag["NorneShrineX"] = NorneShrineArea.X;
            tag["NorneShrineY"] = NorneShrineArea.Y;
            tag["NorneShrineW"] = NorneShrineArea.Width;
            tag["NorneShrineH"] = NorneShrineArea.Height;
            tag["HeimdallWatchtowerX"] = HeimdallWatchtowerArea.X;
            tag["HeimdallWatchtowerY"] = HeimdallWatchtowerArea.Y;
            tag["HeimdallWatchtowerW"] = HeimdallWatchtowerArea.Width;
            tag["HeimdallWatchtowerH"] = HeimdallWatchtowerArea.Height;
            tag["BifrostGateX"] = BifrostGateArea.X;
            tag["BifrostGateY"] = BifrostGateArea.Y;
            tag["BifrostGateW"] = BifrostGateArea.Width;
            tag["BifrostGateH"] = BifrostGateArea.Height;
            tag["GiantsBarrowX"] = GiantsBarrowArea.X;
            tag["GiantsBarrowY"] = GiantsBarrowArea.Y;
            tag["GiantsBarrowW"] = GiantsBarrowArea.Width;
            tag["GiantsBarrowH"] = GiantsBarrowArea.Height;
        }

        public override void LoadWorldData(TagCompound tag)
        {
            downedFenrir = tag.ContainsKey("downedFenrir");
            downedNidhogg = tag.ContainsKey("downedNidhogg");
            downedSurtr = tag.ContainsKey("downedSurtr");
            downedHel = tag.ContainsKey("downedHel");
            ValhallaHallArea = new Rectangle(tag.GetInt("ValhallaHallX"), tag.GetInt("ValhallaHallY"), tag.GetInt("ValhallaHallW"), tag.GetInt("ValhallaHallH"));
            HelsHollowArea = new Rectangle(tag.GetInt("HelsHollowX"), tag.GetInt("HelsHollowY"), tag.GetInt("HelsHollowW"), tag.GetInt("HelsHollowH"));
            YggdrasilArea = new Rectangle(tag.GetInt("YggdrasilX"), tag.GetInt("YggdrasilY"), tag.GetInt("YggdrasilW"), tag.GetInt("YggdrasilH"));
            StrandedLongshipArea = new Rectangle(tag.GetInt("StrandedLongshipX"), tag.GetInt("StrandedLongshipY"), tag.GetInt("StrandedLongshipW"), tag.GetInt("StrandedLongshipH"));
            NorneShrineArea = new Rectangle(tag.GetInt("NorneShrineX"), tag.GetInt("NorneShrineY"), tag.GetInt("NorneShrineW"), tag.GetInt("NorneShrineH"));
            HeimdallWatchtowerArea = new Rectangle(tag.GetInt("HeimdallWatchtowerX"), tag.GetInt("HeimdallWatchtowerY"), tag.GetInt("HeimdallWatchtowerW"), tag.GetInt("HeimdallWatchtowerH"));
            BifrostGateArea = new Rectangle(tag.GetInt("BifrostGateX"), tag.GetInt("BifrostGateY"), tag.GetInt("BifrostGateW"), tag.GetInt("BifrostGateH"));
            GiantsBarrowArea = new Rectangle(tag.GetInt("GiantsBarrowX"), tag.GetInt("GiantsBarrowY"), tag.GetInt("GiantsBarrowW"), tag.GetInt("GiantsBarrowH"));
        }

        public override void NetSend(BinaryWriter writer)
        {
            writer.Write(downedFenrir);
            writer.Write(downedNidhogg);
            writer.Write(downedSurtr);
            writer.Write(downedHel);
            writer.Write(ValhallaHallArea.X);
            writer.Write(ValhallaHallArea.Y);
            writer.Write(ValhallaHallArea.Width);
            writer.Write(ValhallaHallArea.Height);
            writer.Write(HelsHollowArea.X);
            writer.Write(HelsHollowArea.Y);
            writer.Write(HelsHollowArea.Width);
            writer.Write(HelsHollowArea.Height);
            writer.Write(YggdrasilArea.X);
            writer.Write(YggdrasilArea.Y);
            writer.Write(YggdrasilArea.Width);
            writer.Write(YggdrasilArea.Height);
            writer.Write(StrandedLongshipArea.X);
            writer.Write(StrandedLongshipArea.Y);
            writer.Write(StrandedLongshipArea.Width);
            writer.Write(StrandedLongshipArea.Height);
            writer.Write(NorneShrineArea.X);
            writer.Write(NorneShrineArea.Y);
            writer.Write(NorneShrineArea.Width);
            writer.Write(NorneShrineArea.Height);
            writer.Write(HeimdallWatchtowerArea.X);
            writer.Write(HeimdallWatchtowerArea.Y);
            writer.Write(HeimdallWatchtowerArea.Width);
            writer.Write(HeimdallWatchtowerArea.Height);
            writer.Write(BifrostGateArea.X);
            writer.Write(BifrostGateArea.Y);
            writer.Write(BifrostGateArea.Width);
            writer.Write(BifrostGateArea.Height);
            writer.Write(GiantsBarrowArea.X);
            writer.Write(GiantsBarrowArea.Y);
            writer.Write(GiantsBarrowArea.Width);
            writer.Write(GiantsBarrowArea.Height);
        }

        public override void NetReceive(BinaryReader reader)
        {
            downedFenrir = reader.ReadBoolean();
            downedNidhogg = reader.ReadBoolean();
            downedSurtr = reader.ReadBoolean();
            downedHel = reader.ReadBoolean();
            ValhallaHallArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            HelsHollowArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            YggdrasilArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            StrandedLongshipArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            NorneShrineArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            HeimdallWatchtowerArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            BifrostGateArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            GiantsBarrowArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
        }
    }
}
