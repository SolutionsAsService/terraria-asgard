using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Legs)]
    public class DraugrGreaves : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 10000;
            Item.rare = ItemRarityID.Green;
            Item.defense = 4;
        }

        public override void UpdateEquip(Player player)
        {
            player.moveSpeed += 0.05f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.RuneStone>(), 6).AddIngredient(ItemID.IronBar, 12).AddIngredient(ItemID.Bone, 8).AddTile(TileID.Anvils).Register();
        }
    }
}
