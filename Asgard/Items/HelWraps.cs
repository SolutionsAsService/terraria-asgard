using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Legs)]
    public class HelWraps : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 90000;
            Item.rare = ItemRarityID.Red;
            Item.defense = 10;
        }

        public override void UpdateEquip(Player player)
        {
            player.moveSpeed += 0.1f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.HelsCrownShard>(), 5).AddIngredient(ItemID.Silk, 8).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
