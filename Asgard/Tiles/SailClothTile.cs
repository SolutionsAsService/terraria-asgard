using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Tiles
{
    public class SailClothTile : ModTile
    {
        public override void SetStaticDefaults()
        {
            Main.tileSolid[Type] = true;
            Main.tileMergeDirt[Type] = true;
            Main.tileBlockLight[Type] = true;
            AddMapEntry(new Color(216, 206, 172));
            DustType = DustID.Silk;
            HitSound = new SoundStyle("Asgard/Sounds/rune_tink", 3) { Volume = 0.8f, MaxInstances = 5 };
            MineResist = 1.0f;
            MinPick = 0;
        }
    }
}
