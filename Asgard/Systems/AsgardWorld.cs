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
        public static Rectangle FrostGiantHallArea;
        public static Rectangle JotunWatchtowerArea;
        public static Rectangle IcebornDrakkarArea;
        public static Rectangle FimbulCryptOneArea;
        public static Rectangle FimbulCryptTwoArea;
        public static Rectangle FimbulCryptThreeArea;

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
            FrostGiantHallArea = Rectangle.Empty;
            JotunWatchtowerArea = Rectangle.Empty;
            IcebornDrakkarArea = Rectangle.Empty;
            FimbulCryptOneArea = Rectangle.Empty;
            FimbulCryptTwoArea = Rectangle.Empty;
            FimbulCryptThreeArea = Rectangle.Empty;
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
            tag["FrostGiantHallX"] = FrostGiantHallArea.X;
            tag["FrostGiantHallY"] = FrostGiantHallArea.Y;
            tag["FrostGiantHallW"] = FrostGiantHallArea.Width;
            tag["FrostGiantHallH"] = FrostGiantHallArea.Height;
            tag["JotunWatchtowerX"] = JotunWatchtowerArea.X;
            tag["JotunWatchtowerY"] = JotunWatchtowerArea.Y;
            tag["JotunWatchtowerW"] = JotunWatchtowerArea.Width;
            tag["JotunWatchtowerH"] = JotunWatchtowerArea.Height;
            tag["IcebornDrakkarX"] = IcebornDrakkarArea.X;
            tag["IcebornDrakkarY"] = IcebornDrakkarArea.Y;
            tag["IcebornDrakkarW"] = IcebornDrakkarArea.Width;
            tag["IcebornDrakkarH"] = IcebornDrakkarArea.Height;
            tag["FimbulCryptOneX"] = FimbulCryptOneArea.X;
            tag["FimbulCryptOneY"] = FimbulCryptOneArea.Y;
            tag["FimbulCryptOneW"] = FimbulCryptOneArea.Width;
            tag["FimbulCryptOneH"] = FimbulCryptOneArea.Height;
            tag["FimbulCryptTwoX"] = FimbulCryptTwoArea.X;
            tag["FimbulCryptTwoY"] = FimbulCryptTwoArea.Y;
            tag["FimbulCryptTwoW"] = FimbulCryptTwoArea.Width;
            tag["FimbulCryptTwoH"] = FimbulCryptTwoArea.Height;
            tag["FimbulCryptThreeX"] = FimbulCryptThreeArea.X;
            tag["FimbulCryptThreeY"] = FimbulCryptThreeArea.Y;
            tag["FimbulCryptThreeW"] = FimbulCryptThreeArea.Width;
            tag["FimbulCryptThreeH"] = FimbulCryptThreeArea.Height;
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
            FrostGiantHallArea = new Rectangle(tag.GetInt("FrostGiantHallX"), tag.GetInt("FrostGiantHallY"), tag.GetInt("FrostGiantHallW"), tag.GetInt("FrostGiantHallH"));
            JotunWatchtowerArea = new Rectangle(tag.GetInt("JotunWatchtowerX"), tag.GetInt("JotunWatchtowerY"), tag.GetInt("JotunWatchtowerW"), tag.GetInt("JotunWatchtowerH"));
            IcebornDrakkarArea = new Rectangle(tag.GetInt("IcebornDrakkarX"), tag.GetInt("IcebornDrakkarY"), tag.GetInt("IcebornDrakkarW"), tag.GetInt("IcebornDrakkarH"));
            FimbulCryptOneArea = new Rectangle(tag.GetInt("FimbulCryptOneX"), tag.GetInt("FimbulCryptOneY"), tag.GetInt("FimbulCryptOneW"), tag.GetInt("FimbulCryptOneH"));
            FimbulCryptTwoArea = new Rectangle(tag.GetInt("FimbulCryptTwoX"), tag.GetInt("FimbulCryptTwoY"), tag.GetInt("FimbulCryptTwoW"), tag.GetInt("FimbulCryptTwoH"));
            FimbulCryptThreeArea = new Rectangle(tag.GetInt("FimbulCryptThreeX"), tag.GetInt("FimbulCryptThreeY"), tag.GetInt("FimbulCryptThreeW"), tag.GetInt("FimbulCryptThreeH"));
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
            writer.Write(FrostGiantHallArea.X);
            writer.Write(FrostGiantHallArea.Y);
            writer.Write(FrostGiantHallArea.Width);
            writer.Write(FrostGiantHallArea.Height);
            writer.Write(JotunWatchtowerArea.X);
            writer.Write(JotunWatchtowerArea.Y);
            writer.Write(JotunWatchtowerArea.Width);
            writer.Write(JotunWatchtowerArea.Height);
            writer.Write(IcebornDrakkarArea.X);
            writer.Write(IcebornDrakkarArea.Y);
            writer.Write(IcebornDrakkarArea.Width);
            writer.Write(IcebornDrakkarArea.Height);
            writer.Write(FimbulCryptOneArea.X);
            writer.Write(FimbulCryptOneArea.Y);
            writer.Write(FimbulCryptOneArea.Width);
            writer.Write(FimbulCryptOneArea.Height);
            writer.Write(FimbulCryptTwoArea.X);
            writer.Write(FimbulCryptTwoArea.Y);
            writer.Write(FimbulCryptTwoArea.Width);
            writer.Write(FimbulCryptTwoArea.Height);
            writer.Write(FimbulCryptThreeArea.X);
            writer.Write(FimbulCryptThreeArea.Y);
            writer.Write(FimbulCryptThreeArea.Width);
            writer.Write(FimbulCryptThreeArea.Height);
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
            FrostGiantHallArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            JotunWatchtowerArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            IcebornDrakkarArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            FimbulCryptOneArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            FimbulCryptTwoArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            FimbulCryptThreeArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
        }
    }
}
