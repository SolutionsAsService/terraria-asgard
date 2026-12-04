using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Legs)]
    public class WargWraps : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 9000;
            Item.rare = ItemRarityID.Green;
            Item.defense = 3;
        }

        public override void UpdateEquip(Player player)
        {
            player.jumpSpeedBoost += 1.0f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.WargPelt>(), 8).AddIngredient(ItemID.Leather, 4).AddTile(TileID.Anvils).Register();
        }
    }
}
