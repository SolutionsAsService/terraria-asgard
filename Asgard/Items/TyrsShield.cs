using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class TyrsShield : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 34;
            Item.height = 34;
            Item.rare = ItemRarityID.Lime;
            Item.value = 50000;
            Item.accessory = true;
            Item.defense = 5;
        }

        public override void UpdateAccessory(Player player, bool hideVisual)
        {
            player.noKnockback = true;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ItemID.IronBar, 12).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 4).AddTile(TileID.Anvils).Register();
        }
    }
}
