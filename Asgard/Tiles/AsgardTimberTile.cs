using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Tiles
{
    public class AsgardTimberTile : ModTile
    {
        public override void SetStaticDefaults()
        {
            Main.tileSolid[Type] = true;
            Main.tileMergeDirt[Type] = true;
            Main.tileBlockLight[Type] = true;
            AddMapEntry(new Color(138, 106, 58));
            DustType = DustID.WoodFurniture;
            HitSound = new SoundStyle("Asgard/Sounds/rune_tink", 3) { Volume = 0.8f, MaxInstances = 5 };
            MineResist = 2.0f;
            MinPick = 0;
        }
    }
}
