using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Legs)]
    public class ValkyrieSkirt : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 50000;
            Item.rare = ItemRarityID.Lime;
            Item.defense = 9;
        }

        public override void UpdateEquip(Player player)
        {
            player.moveSpeed += 0.1f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ValkyrieFeather>(), 8).AddIngredient(ItemID.SilverBar, 8).AddTile(TileID.Anvils).Register();
        }
    }
}
