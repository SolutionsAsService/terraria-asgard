using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class BifrostBoots : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 38;
            Item.height = 32;
            Item.rare = ItemRarityID.Green;
            Item.value = 30000;
            Item.accessory = true;
            Item.defense = 0;
        }

        public override void UpdateAccessory(Player player, bool hideVisual)
        {
            player.moveSpeed += 0.1f;
            player.accRunSpeed = 6.5f;
            player.noFallDmg = true;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.RainbowShard>(), 5).AddIngredient(ItemID.Leather, 6).AddTile(TileID.Anvils).Register();
        }
    }
}
