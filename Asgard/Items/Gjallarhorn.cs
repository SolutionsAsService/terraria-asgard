using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class Gjallarhorn : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 46;
            Item.height = 40;
            Item.rare = ItemRarityID.Lime;
            Item.value = 80000;
            Item.accessory = true;
            Item.defense = 2;
        }

        public override void UpdateAccessory(Player player, bool hideVisual)
        {
            player.moveSpeed += 0.2f;
            player.GetCritChance(DamageClass.Generic) += 8;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.RainbowShard>(), 6).AddIngredient(ItemID.GoldBar, 8).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 4).AddTile(TileID.Anvils).Register();
        }
    }
}
