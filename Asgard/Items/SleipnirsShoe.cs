using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class SleipnirsShoe : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 30;
            Item.height = 32;
            Item.rare = ItemRarityID.Lime;
            Item.value = 70000;
            Item.accessory = true;
            Item.defense = 0;
        }

        public override void UpdateAccessory(Player player, bool hideVisual)
        {
            player.moveSpeed += 0.1f;
            player.accRunSpeed = 7.5f;
            player.jumpSpeedBoost += 2.0f;
            player.noFallDmg = true;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.SleipnirHair>(), 6).AddIngredient(ItemID.IronBar, 6).AddIngredient(ModContent.ItemType<Items.BifrostBoots>(), 1).AddTile(TileID.Anvils).Register();
        }
    }
}
