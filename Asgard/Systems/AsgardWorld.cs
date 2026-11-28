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
        public static Rectangle ValhallaHallArea;
        public static Rectangle HelsHollowArea;

        public static bool InArea(Player player, Rectangle area)
        {
            return area.Width > 0 && area.Contains(player.Center.ToTileCoordinates());
        }

        public override void ClearWorld()
        {
            downedFenrir = false;
            ValhallaHallArea = Rectangle.Empty;
            HelsHollowArea = Rectangle.Empty;
        }

        public override void SaveWorldData(TagCompound tag)
        {
            if (downedFenrir) { tag["downedFenrir"] = true; }
            tag["ValhallaHallX"] = ValhallaHallArea.X;
            tag["ValhallaHallY"] = ValhallaHallArea.Y;
            tag["ValhallaHallW"] = ValhallaHallArea.Width;
            tag["ValhallaHallH"] = ValhallaHallArea.Height;
            tag["HelsHollowX"] = HelsHollowArea.X;
            tag["HelsHollowY"] = HelsHollowArea.Y;
            tag["HelsHollowW"] = HelsHollowArea.Width;
            tag["HelsHollowH"] = HelsHollowArea.Height;
        }

        public override void LoadWorldData(TagCompound tag)
        {
            downedFenrir = tag.ContainsKey("downedFenrir");
            ValhallaHallArea = new Rectangle(tag.GetInt("ValhallaHallX"), tag.GetInt("ValhallaHallY"), tag.GetInt("ValhallaHallW"), tag.GetInt("ValhallaHallH"));
            HelsHollowArea = new Rectangle(tag.GetInt("HelsHollowX"), tag.GetInt("HelsHollowY"), tag.GetInt("HelsHollowW"), tag.GetInt("HelsHollowH"));
        }

        public override void NetSend(BinaryWriter writer)
        {
            writer.Write(downedFenrir);
            writer.Write(ValhallaHallArea.X);
            writer.Write(ValhallaHallArea.Y);
            writer.Write(ValhallaHallArea.Width);
            writer.Write(ValhallaHallArea.Height);
            writer.Write(HelsHollowArea.X);
            writer.Write(HelsHollowArea.Y);
            writer.Write(HelsHollowArea.Width);
            writer.Write(HelsHollowArea.Height);
        }

        public override void NetReceive(BinaryReader reader)
        {
            downedFenrir = reader.ReadBoolean();
            ValhallaHallArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
            HelsHollowArea = new Rectangle(reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32(), reader.ReadInt32());
        }
    }
}
